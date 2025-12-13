import logging
import sys
from typing import TYPE_CHECKING

from numpy.random import PCG64, Generator

from application.chaos_game import ChaosGame
from application.factories.renderer import RendererFactory
from application.factories.variation import VariationFactory
from domain.entities.palette import Palette
from exceptions.program_error import ProgramError
from infrastructure.input_data_producer import InputDataProducer
from infrastructure.params_parsers.cli_parser import CustomArgsParser
from infrastructure.params_parsers.json_parser import JsonParser
from infrastructure.visualizers.png import PNGVisualizer

if TYPE_CHECKING:
    from domain.entities.affine import Affine
    from domain.entities.plot import Plot
    from domain.interfaces.variation import IVariation

logging.basicConfig(format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger().setLevel(logging.INFO)


logger = logging.getLogger(__name__)


def main() -> None:
    """Точка запуска приложения."""
    cli_parser: CustomArgsParser = CustomArgsParser.configure_parser()
    config_parser: JsonParser = JsonParser()
    variation_factory: VariationFactory = VariationFactory()
    renderer_factory: RendererFactory = RendererFactory()
    palette: Palette = Palette()
    visiulizer: PNGVisualizer = PNGVisualizer()

    date_producer: InputDataProducer = InputDataProducer(
        cli_parser, config_parser, variation_factory
    )

    try:
        params = date_producer.create_params()

        bit_generator: PCG64 = PCG64(params.seed)
        generator: Generator = Generator(bit_generator)

        affine_array: list[Affine] = date_producer.create_affines(generator)
        variations: list[tuple[IVariation, float]] = date_producer.create_variations(
            generator
        )

        chaos_game: ChaosGame = ChaosGame(renderer_factory)

        plot: Plot = chaos_game.run(params, palette, affine_array, variations)

        logger.info("Saving image")
        visiulizer.create_image(plot, params.output_path)

    except ProgramError as e:
        logger.exception(e.msg)
        sys.exit(e.exit_code)
    except Exception:
        logging.exception("Something went wrong")
        sys.exit(1)

    logger.info("Program finished successful")


if __name__ == "__main__":
    main()
