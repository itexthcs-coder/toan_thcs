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

def bt_dang15_p3_b2_c10_hh8(self):
    # Dạng 15: Khối bát diện ghép bởi hai hình chóp tứ giác đều bằng nhau chung đáy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([3, 6, 9, 12])
        h = random.choice([4, 5, 6, 7, 8, 9, 10])
        khoang_cach = 2 * h
        v_mot_chop = ((a ** 2) * h) // 3
        v_tong = 2 * v_mot_chop
        kq_str = str(v_tong)

        noidungcauhoi = ('''Người ta ghép hai hình chóp tứ giác đều giống hệt nhau bằng cách dán khít hai mặt đáy của chúng lại để tạo thành một khối đa diện $8$ mặt. Biết cạnh đáy mỗi hình chóp là $%s\\text{ cm}$ và khoảng cách giữa hai đỉnh đối diện của khối ghép là $%s\\text{ cm}$. Tính thể tích của khối hình tạo thành (đơn vị: $\\text{cm}^3$).'''
                         % (a, khoang_cach))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''
\\begin{center}
\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.3,-1.1);
\\coordinate (C) at (2.5,-1.1);
\\coordinate (D) at (3.8,0);
\\coordinate (O) at ($(A)!0.5!(C)$);
\\coordinate (S1) at ($(O)+(0,2.3)$);
\\coordinate (S2) at ($(O)+(0,-2.3)$);
\\draw[line width=1pt] (S1)--(B) (S1)--(C) (S1)--(D) (S2)--(B) (S2)--(C) (S2)--(D) (B)--(C)--(D);
\\draw[line width=1pt, dashed] (S1)--(A) (S2)--(A) (A)--(B) (A)--(D) (S1)--(S2);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\fill (S1) circle (1pt) node[above] {$S_1$};
\\fill (S2) circle (1pt) node[below] {$S_2$};
\\end{tikzpicture}
\\end{center}

Vì hai hình chóp tứ giác đều giống hệt nhau nên chiều cao của mỗi hình chóp là:\\
$h = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
Thể tích của mỗi hình chóp tứ giác đều là:\\
$V_1 = \\dfrac{1}{3} \\cdot %s^2 \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
Thể tích của khối đa diện tạo thành là:\\
$V = 2 V_1 = 2 \\cdot %s = %s\\text{ (cm}^3\\text{)}$.'''
                   % (khoang_cach, h, a, h, v_mot_chop, v_mot_chop, v_tong))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
