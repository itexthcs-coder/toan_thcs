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

def bt_dang14_p4_b1_c3_hh7(self):
    # Dạng 14: Bài toán chia tỉ lệ góc và vẽ thêm tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoy = random.choice([100, 120, 130, 150, 160])
        xoz = (2 * xoy) // 5
        yoz = (3 * xoy) // 5
        zom = yoz // 2
        xom = xoz + zom

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (x) at (3,0);
\\coordinate (y) at (-2.4,1.6);
\\coordinate (z) at (1.5,2.2);
\\coordinate (m) at (-0.6,2.5);
\\draw[line width=1pt] (O)--(x) (O)--(y) (O)--(z) (O)--(m);
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (x) circle (1pt) node[right] {$x$};
\\fill (y) circle (1pt) node[above left] {$y$};
\\fill (z) circle (1pt) node[above right] {$z$};
\\fill (m) circle (1pt) node[above] {$m$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho góc $\\widehat{xOy} = %s^\\circ$. Vẽ tia $Oz$ nằm trong góc $\\widehat{xOy}$ sao cho $\\widehat{xOz} = \\dfrac{2}{3}\\widehat{yOz}$. Vẽ tia $Om$ là tia phân giác của góc $\\widehat{yOz}$. Tính số đo góc $\\widehat{xOm}$.\\\\
%s""" % (xoy, hinh_ve))

        loigiai = ("""Vì tia $Oz$ nằm trong góc $\\widehat{xOy}$ nên $\\widehat{xOz} + \\widehat{yOz} = \\widehat{xOy} = %s^\\circ$.\\\\
Mặt khác $\\widehat{xOz} = \\dfrac{2}{3}\\widehat{yOz}$, thay vào hệ thức trên ta được:\\\\
$\\dfrac{2}{3}\\widehat{yOz} + \\widehat{yOz} = %s^\\circ$\\\\
$\\dfrac{5}{3}\\widehat{yOz} = %s^\\circ$\\\\
$\\widehat{yOz} = %s^\\circ : \\dfrac{5}{3} = %s^\\circ$.\\\\
Suy ra $\\widehat{xOz} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vì tia $Om$ là tia phân giác của góc $\\widehat{yOz}$ nên:\\\\
$\\widehat{zOm} = \\dfrac{1}{2}\\widehat{yOz} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì tia $Oz$ nằm giữa hai tia $Ox$ và $Om$ nên:\\\\
$\\widehat{xOm} = \\widehat{xOz} + \\widehat{zOm} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
Vậy $\\widehat{xOm} = %s^\\circ$.""" % (
            xoy, xoy, xoy, xoy, yoz, xoy, yoz, xoz, yoz, zom, xoz, zom, xom, xom
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
