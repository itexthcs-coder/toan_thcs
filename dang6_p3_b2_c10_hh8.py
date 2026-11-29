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
from pdf2image import convert_from_path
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
from PyQt5.QtGui import QIcon, QPixmap, QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang6_p3_b2_c10_hh8(self):
    # Dạng 6: Tính diện tích xung quanh hình chóp tam giác đều khi biết cạnh đáy và cạnh bên
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [(6, 5, 4), (10, 13, 12), (12, 10, 8), (16, 17, 15), (18, 15, 12)]
        a, b, d = random.choice(bo_so)
        nua_a = a // 2
        sxq = (3 * a * d) // 2
        kq_str = str(sxq)

        noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có cạnh đáy bằng $%s\\text{ cm}$ và cạnh bên bằng $%s\\text{ cm}$. Tính diện tích xung quanh của hình chóp đó (đơn vị: $\\text{cm}^2$).'''
                         % (a, b))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''
\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (1.6,-1.5);
\\coordinate (C) at (4.2,0);
\\coordinate (I) at ($(B)!0.5!(C)$);
\\coordinate (H) at ($(A)!0.6667!(I)$);
\\coordinate (S) at ($(H)+(0,3.2)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(I);
\\draw[line width=1pt, dashed] (A)--(C) (A)--(I) (S)--(H);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (I) circle (1pt) node[below right] {$I$};
\\fill (H) circle (1pt) node[below left] {$H$};
\\fill (S) circle (1pt) node[above] {$S$};
\\end{tikzpicture}
\\end{center}

Gọi $I$ là trung điểm của cạnh đáy $BC$. Vì tam giác $SBC$ cân tại $S$ nên $SI \\perp BC$, do đó $SI$ là trung đoạn của hình chóp.\\
Ta có $IC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
Áp dụng định lí Pythagore cho tam giác $SIC$ vuông tại $I$, ta có:\\
$SI^2 = SC^2 - IC^2 = %s^2 - %s^2 = %s - %s = %s$, suy ra $SI = %s\\text{ (cm)}$.\\
Diện tích xung quanh của hình chóp tam giác đều $S.ABC$ là:\\
$S_{xq} = p \\cdot d = \\dfrac{3 \\cdot %s}{2} \\cdot %s = %s\\text{ (cm}^2\\text{)}$.'''
                   % (a, nua_a, b, nua_a, b**2, nua_a**2, d**2, d, a, d, sxq))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
