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

def bt_dang15_p4_b1_c3_hh7(self):
    # Dạng 15: Ba đường thẳng đồng quy tạo thành các cặp góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xoy = random.choice([35, 40, 45, 50, 55])
        yoz = random.choice([55, 60, 65, 70, 75])
        xoz = xoy + yoz
        zoxp = 180 - xoz

        hinh_ve = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (x) at (-3,0);
\\coordinate (xp) at (3,0);
\\coordinate (y) at (-1.8,2.0);
\\coordinate (yp) at (1.8,-2.0);
\\coordinate (z) at (0.9,2.4);
\\coordinate (zp) at (-0.9,-2.4);
\\draw[line width=1pt] (x)--(xp) (y)--(yp) (z)--(zp);
\\fill (O) circle (1pt) node[below left] {$O$};
\\fill (x) circle (1pt) node[left] {$x$};
\\fill (xp) circle (1pt) node[right] {$x'$};
\\fill (y) circle (1pt) node[above left] {$y$};
\\fill (yp) circle (1pt) node[below right] {$y'$};
\\fill (z) circle (1pt) node[above right] {$z$};
\\fill (zp) circle (1pt) node[below left] {$z'$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Ba đường thẳng $xx', yy', zz'$ cùng đi qua điểm $O$. Biết $\\widehat{xOy} = %s^\\circ$ và $\\widehat{yOz} = %s^\\circ$ (tia $Oy$ nằm trong góc $\\widehat{xOz}$). Tính số đo các góc $\\widehat{x'Oz'}$ và $\\widehat{zOx'}$.\\\\
%s""" % (xoy, yoz, hinh_ve))

        loigiai = ("""Vì tia $Oy$ nằm trong góc $\\widehat{xOz}$ nên:\\\\
$\\widehat{xOz} = \\widehat{xOy} + \\widehat{yOz} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\
Vì hai đường thẳng $xx'$ và $zz'$ cắt nhau tại $O$ nên hai góc $\\widehat{x'Oz'}$ và $\\widehat{xOz}$ là hai góc đối đỉnh.\\\\
Suy ra $\\widehat{x'Oz'} = \\widehat{xOz} = %s^\\circ$.\\\\
Mặt khác, hai góc $\\widehat{zOx'}$ và $\\widehat{xOz}$ là hai góc kề bù nên:\\\\
$\\widehat{zOx'} + \\widehat{xOz} = 180^\\circ$\\\\
$\\widehat{zOx'} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
Vậy $\\widehat{x'Oz'} = %s^\\circ$ và $\\widehat{zOx'} = %s^\\circ$.""" % (
            xoy, yoz, xoz, xoz, xoz, zoxp, xoz, zoxp
        ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
