API types
=========

Unnamed types
-------------

.. py:function:: unnamed()

   :Returns:

       :class:`float` or :obj:`None`
           A value or nothing.

       :class:`float` | :obj:`None`
           A union type.

       :class:`float`, :obj:`None`
           A pair of types.

Named parameter
---------------

.. py:function:: named(value)

   :Parameters:

       **value** : float
           A named parameter.

Multi-paragraph descriptions
----------------------------

.. py:function:: two_parameters(first, second)

   :param str first: About first.

      Second paragraph.
   :param str second: About second.

      .. versionadded:: 1.0

.. py:function:: one_parameter(single)

   :param str single: About single.

      Second paragraph.
