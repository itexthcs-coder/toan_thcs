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

def bt_dang13_p4_b1_c3_hh7(self):
    # Dạng 13: Bài toán nhiều tia chung gốc (kết hợp góc vuông và góc kề bù)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoy = random.choice([35, 40, 45, 50, 55])
        yot = 90 - xoy
        if xoy == 45:
            ket_luan = "Ta thấy tia $Oy$ nằm giữa hai tia $Ox, Ot$ và $\\widehat{xOy} = \\widehat{yOt} = 45^\\circ$ nên tia $Oy$ là tia phân giác của góc $\\widehat{xOt}$."
        else:
            ket_luan = "Ta thấy $\\widehat{xOy} = %s^\\circ \\neq %s^\\circ = \\widehat{yOt}$ nên tia $Oy$ không phải là tia phân giác của góc $\\widehat{xOt}$." % (xoy, yot)

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (x) at (-3,0);
\\coordinate (z) at (3,0);
\\coordinate (t) at (0,2.5);
\\coordinate (y) at (-1.8,1.8);
\\draw[line width=1pt] (x)--(z) (O)--(t) (O)--(y);
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (x) circle (1pt) node[left] {$x$};
\\fill (z) circle (1pt) node[right] {$z$};
\\fill (t) circle (1pt) node[above] {$t$};
\\fill (y) circle (1pt) node[above left] {$y$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho hai góc kề bù $\\widehat{xOy}$ và $\\widehat{yOz}$ biết $\\widehat{xOy} = %s^\\circ$. Trên cùng một nửa mặt phẳng bờ $xz$ chứa tia $Oy$, vẽ tia $Ot$ vuông góc với tia $Ox$. Tính số đo góc $\\widehat{yOt}$ và kiểm tra xem tia $Oy$ có phải là tia phân giác của góc $\\widehat{xOt}$ hay không.\\\\
%s""" % (xoy, hinh_ve))

        loigiai = ("""Vì tia $Ot$ vuông góc với tia $Ox$ nên $\\widehat{xOt} = 90^\\circ$.\\\\
Trên cùng một nửa mặt phẳng bờ chứa tia $Ox$, ta có $\\widehat{xOy} < \\widehat{xOt}$ (vì $%s^\\circ < 90^\\circ$) nên tia $Oy$ nằm giữa hai tia $Ox$ và $Ot$.\\\\
Do đó: $\\widehat{xOy} + \\widehat{yOt} = \\widehat{xOt}$\\\\
$\\widehat{yOt} = \\widehat{xOt} - \\widehat{xOy} = 90^\\circ - %s^\\circ = %s^\\circ$.\\\\
%s""" % (xoy, xoy, yot, ket_luan))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
