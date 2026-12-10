# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
from functools import wraps

def bt_dang8_p4_b2_c7_ds7(self):
    # Dạng 8: Chứng minh đa thức không có nghiệm bằng đánh giá lũy thừa bậc chẵn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a4 = random.choice([2, 3, 4, 5, 6])
        a2 = random.choice([2, 3, 4, 5, 7])
        a0 = random.choice([1, 2, 3, 4, 5, 8])

        noidungcauhoi = ('''Cho đa thức $K(x) = %sx^4 + %sx^2 + %s$.\\*
Chứng minh rằng đa thức $K(x)$ không có nghiệm với mọi giá trị của biến $x$.'''
                         % (a4, a2, a0))

        loigiai = ('''Với mọi số thực $x$, ta luôn có:\\*
$x^4 = (x^2)^2 \\ge 0 \\Rightarrow %sx^4 \\ge 0$\\*
và $x^2 \\ge 0 \\Rightarrow %sx^2 \\ge 0$.\\*
Do đó, với mọi giá trị của $x$, ta có:\\*
$K(x) = %sx^4 + %sx^2 + %s \\ge 0 + 0 + %s = %s > 0$.\\*
Như vậy, không tồn tại giá trị nào của $x$ để $K(x) = 0$.\\*
Vậy đa thức $K(x)$ không có nghiệm.'''
                   % (a4, a2, a4, a2, a0, a0, a0))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
