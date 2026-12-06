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

def bt_dang4_p4_b1_c3_hh7(self):
    # Dạng 4: Tính chất vuông góc của hai tia phân giác của hai góc kề bù
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoy = random.choice([48, 56, 64, 68, 72, 76, 84, 104, 112, 124])
        yoz = 180 - xoy
        moy = xoy // 2
        noy = yoz // 2

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (x) at (-3.2,0);
\\coordinate (z) at (3.2,0);
\\coordinate (y) at (-0.8,2.5);
\\coordinate (m) at (-2.4,1.6);
\\coordinate (n) at (1.8,2.1);
\\draw[line width=1pt] (x)--(z) (O)--(y) (O)--(m) (O)--(n);
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (x) circle (1pt) node[left] {$x$};
\\fill (z) circle (1pt) node[right] {$z$};
\\fill (y) circle (1pt) node[above] {$y$};
\\fill (m) circle (1pt) node[above left] {$m$};
\\fill (n) circle (1pt) node[above right] {$n$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho hai góc kề bù $\\widehat{xOy}$ và $\\widehat{yOz}$ ($\\widehat{xOy} = %s^\\circ$). Gọi $Om$ và $On$ lần lượt là tia phân giác của các góc $\\widehat{xOy}$ và $\\widehat{yOz}$. Tính số đo góc $\\widehat{mOn}$ và rút ra nhận xét về vị trí của hai tia $Om, On$.
%s""" % (xoy, hinh_ve))

        loigiai = ("""Vì hai góc $\\widehat{xOy}$ và $\\widehat{yOz}$ là hai góc kề bù nên:\\\\
$\\widehat{xOy} + \\widehat{yOz} = 180^\\circ \\Rightarrow \\widehat{yOz} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vì $Om$ là tia phân giác của góc $\\widehat{xOy}$ nên:\\\\
$\\widehat{mOy} = \\dfrac{1}{2}\\widehat{xOy} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì $On$ là tia phân giác của góc $\\widehat{yOz}$ nên:\\\\
$\\widehat{nOy} = \\dfrac{1}{2}\\widehat{yOz} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
Vì tia $Oy$ nằm giữa hai tia $Om$ và $On$ nên:\\\\
$\\widehat{mOn} = \\widehat{mOy} + \\widehat{nOy} = %s^\\circ + %s^\\circ = 90^\\circ$.\\\\
Nhận xét: Hai tia $Om$ và $On$ vuông góc với nhau ($Om \\perp On$).""" % (xoy, yoz, xoy, moy, yoz, noy, moy, noy))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
