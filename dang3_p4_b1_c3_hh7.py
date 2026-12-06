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

def bt_dang3_p4_b1_c3_hh7(self):
    # Dạng 3: Tìm số đo hai góc kề bù khi biết hiệu số đo của chúng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d = random.choice([20, 24, 30, 36, 40, 44, 48, 50, 60, 72, 80])
        aob = (180 + d) // 2
        boc = (180 - d) // 2

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (a) at (-3,0);
\\coordinate (c) at (3,0);
\\coordinate (b) at (1.1,2.3);
\\draw[line width=1pt] (a)--(c) (O)--(b);
\\fill (O) circle (1pt) node[below] {$O$};
\\fill (a) circle (1pt) node[left] {$a$};
\\fill (c) circle (1pt) node[right] {$c$};
\\fill (b) circle (1pt) node[above right] {$b$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho hai góc kề bù $\\widehat{aOb}$ và $\\widehat{bOc}$, biết rằng $\\widehat{aOb} - \\widehat{bOc} = %s^\\circ$. Tính số đo của hai góc $\\widehat{aOb}$ và $\\widehat{bOc}$.\\\\
%s""" % (d, hinh_ve))

        loigiai = ("""Vì hai góc $\\widehat{aOb}$ và $\\widehat{bOc}$ là hai góc kề bù nên tổng số đo của chúng bằng $180^\\circ$:\\\\
$\\widehat{aOb} + \\widehat{bOc} = 180^\\circ$.\\\\
Kết hợp với giả thiết $\\widehat{aOb} - \\widehat{bOc} = %s^\\circ$, ta tính được:\\\\
$\\widehat{aOb} = \\dfrac{180^\\circ + %s^\\circ}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\
$\\widehat{bOc} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy $\\widehat{aOb} = %s^\\circ$ và $\\widehat{bOc} = %s^\\circ$.""" % (d, d, 180 + d, aob, aob, boc, aob, boc))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
