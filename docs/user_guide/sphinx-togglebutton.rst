===========================================
Toggle buttons with ``sphinx-togglebutton``
===========================================

The `sphinx-togglebutton <https://sphinx-togglebutton.readthedocs.io/en/latest/>`__ extension makes admonitions collapsible. Follow their installation instructions, then add it to the ``extensions`` list in your ``conf.py``:

.. code:: python

    extensions = [
        # [...]
        "sphinx_togglebutton"
    ]

Then add the ``dropdown`` class to any admonition directive (shown here on a ``note`` admonition):

.. begin-example-dropdown
.. note::
    :class: dropdown

    Lorem ipsum dolor sit amet, consectetur adipiscing elit.
.. end-example-dropdown

.. tab-set::

    .. tab-item:: rst

        .. include:: ./sphinx-togglebutton.rst
            :start-after: begin-example-dropdown
            :end-before: .. end-example-dropdown
            :code: rst
            :class: highlight

    .. tab-item:: markdown

        .. code-block:: md

            ```{note}
            :class: dropdown

            Lorem ipsum dolor sit amet, consectetur adipiscing elit.
            ```

The ``toggle`` directive hides any other content:

.. toggle::

    A standalone toggle button!
