# -*- coding: utf-8 -*-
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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang5_p4_b1_c3_hh7(self):
    # Dạng 5: Bài toán đại số hóa số đo góc đối đỉnh chứa ẩn x
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        x_val = random.choice([12, 15, 18, 20, 22, 25])
        a1 = random.choice([2, 3])
        a2 = a1 + 2
        b1 = random.choice([10, 15, 20, 25, 30])
        goc_nhon = a1 * x_val + b1
        b2 = a2 * x_val - goc_nhon
        goc_tu = 180 - goc_nhon

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (I) at (0,0);
\\coordinate (a) at (-3,0);
\\coordinate (ap) at (3,0);
\\coordinate (b) at (-1.6,-2.2);
\\coordinate (bp) at (1.6,2.2);
\\draw[line width=1pt] (a)--(ap) (b)--(bp);
\\fill (I) circle (1pt) node[above left] {$I$};
\\fill (a) circle (1pt) node[left] {$a$};
\\fill (ap) circle (1pt) node[right] {$a'$};
\\fill (b) circle (1pt) node[below left] {$b$};
\\fill (bp) circle (1pt) node[above right] {$b'$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Hai đường thẳng $aa'$ và $bb'$ cắt nhau tại điểm $I$. Biết $\\widehat{aIb} = (%sx + %s)^\\circ$ và $\\widehat{a'Ib'} = (%sx - %s)^\\circ$. Tìm giá trị của $x$ và tính số đo các góc tạo thành bởi hai đường thẳng cắt nhau đó.
%s""" % (a1, b1, a2, b2, hinh_ve))

        loigiai = ("""Vì hai đường thẳng $aa'$ và $bb'$ cắt nhau tại $I$ nên $\\widehat{aIb}$ và $\\widehat{a'Ib'}$ là hai góc đối đỉnh.\\\\
Do đó $\\widehat{aIb} = \\widehat{a'Ib'}$, suy ra:\\\\
$%sx + %s = %sx - %s$\\\\
$%sx - %sx = %s + %s$\\\\
$2x = %s$\\\\
$x = %s$.\\\\
Khi đó, ta có: $\\widehat{aIb} = \\widehat{a'Ib'} = %s \\cdot %s + %s = %s^\\circ$.\\\\
Vì $\\widehat{aIb}$ và $\\widehat{aIb'}$ là hai góc kề bù nên:\\\\
$\\widehat{aIb'} = 180^\\circ - \\widehat{aIb} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Suy ra $\\widehat{a'Ib} = \\widehat{aIb'} = %s^\\circ$ (hai góc đối đỉnh).\\\\
Vậy $x = %s$ và bốn góc tạo thành có số đo lần lượt là $%s^\\circ, %s^\\circ, %s^\\circ, %s^\\circ$.""" % (
            a1, b1, a2, b2, a2, a1, b1, b2, b1 + b2, x_val,
            a1, x_val, b1, goc_nhon, goc_nhon, goc_tu, goc_tu,
            x_val, goc_nhon, goc_tu, goc_nhon, goc_tu
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
