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

def bt_dang7_p4_b1_c3_hh7(self):
    # Dạng 7: Kết hợp tính chất tia phân giác và tính chất hai góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoy = random.choice([108, 112, 116, 120, 124, 128, 132, 136, 140])
        xpoz = xoy // 2
        xoz = 180 - xpoz

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (x) at (-3,0);
\\coordinate (xp) at (3,0);
\\coordinate (y) at (1.5,2.2);
\\coordinate (yp) at (-1.5,-2.2);
\\coordinate (z) at (0.8,-2.5);
\\draw[line width=1pt] (x)--(xp) (y)--(yp) (O)--(z);
\\fill (O) circle (1pt) node[above left] {$O$};
\\fill (x) circle (1pt) node[left] {$x$};
\\fill (xp) circle (1pt) node[right] {$x'$};
\\fill (y) circle (1pt) node[above right] {$y$};
\\fill (yp) circle (1pt) node[below left] {$y'$};
\\fill (z) circle (1pt) node[below right] {$z$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Hai đường thẳng $xx'$ và $yy'$ cắt nhau tại $O$ sao cho $\\widehat{xOy} = %s^\\circ$. Vẽ tia $Oz$ là tia phân giác của góc $\\widehat{x'Oy'}$. Tính số đo góc $\\widehat{xOz}$.\\\\
%s""" % (xoy, hinh_ve))

        loigiai = ("""Vì hai đường thẳng $xx'$ và $yy'$ cắt nhau tại $O$ nên $\\widehat{xOy}$ và $\\widehat{x'Oy'}$ là hai góc đối đỉnh.\\\\
Suy ra $\\widehat{x'Oy'} = \\widehat{xOy} = %s^\\circ$.\\\\
Vì tia $Oz$ là tia phân giác của góc $\\widehat{x'Oy'}$ nên:\\\\
$\\widehat{x'Oz} = \\dfrac{1}{2}\\widehat{x'Oy'} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì $Ox$ và $Ox'$ là hai tia đối nhau nên hai góc $\\widehat{xOz}$ và $\\widehat{x'Oz}$ là hai góc kề bù, do đó:\\\\
$\\widehat{xOz} + \\widehat{x'Oz} = 180^\\circ$\\\\
$\\widehat{xOz} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy $\\widehat{xOz} = %s^\\circ$.""" % (xoy, xoy, xpoz, xpoz, xoz, xoz))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
