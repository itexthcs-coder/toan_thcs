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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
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
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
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
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang15_p3_b5_c9_hh8(self):
    # Dạng 15: Tìm cạnh hình vuông lớn khi biết tỉ số diện tích và hiệu chu vi
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        m = random.randint(3, 6)
        n = random.randint(2, m - 1)
        k = random.randint(2, 5)
        canh_lon = m * k
        canh_nho = n * k
        hieu_cv = 4 * (canh_lon - canh_nho)
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.8,0);\n'
            '\\coordinate (C) at (2.8,2.8);\n'
            '\\coordinate (D) at (0,2.8);\n'
            '\\coordinate (A1) at (3.8,0);\n'
            '\\coordinate (B1) at (5.6,0);\n'
            '\\coordinate (C1) at (5.6,1.8);\n'
            '\\coordinate (D1) at (3.8,1.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A1)--(B1)--(C1)--(D1)--cycle;\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (A1) circle (1pt) node[below left] {$A\'$};\n'
            '\\fill (B1) circle (1pt) node[below right] {$B\'$};\n'
            '\\fill (C1) circle (1pt) node[above right] {$C\'$};\n'
            '\\fill (D1) circle (1pt) node[above left] {$D\'$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hai hình vuông $ABCD$ và $A\'B\'C\'D\'$ đồng dạng với nhau. Biết hiệu chu vi của hai hình vuông là $%s\\text{ cm}$ và tỉ số diện tích của hình vuông lớn $ABCD$ so với hình vuông nhỏ $A\'B\'C\'D\'$ là $\\dfrac{%s}{%s}$. Tính độ dài cạnh của hình vuông lớn (đơn vị: cm).%s'''
            % (hieu_cv, m**2, n**2, hinhve)
        )
        
        loigiai = (
            '''Gọi độ dài cạnh của hình vuông lớn $ABCD$ và hình vuông nhỏ $A\'B\'C\'D\'$ lần lượt là $a$ và $b$ ($a > b > 0$, đơn vị: cm).\\
Vì tỉ số diện tích bằng bình phương tỉ số đồng dạng nên $\\left(\\dfrac{a}{b}\\right)^2 = \\dfrac{%s}{%s} \\Rightarrow \\dfrac{a}{b} = \\dfrac{%s}{%s}$.\\
Đặt $a = %s t$ và $b = %s t$ ($t > 0$).\\
Hiệu chu vi của hai hình vuông là $4a - 4b = %s \\Rightarrow a - b = %s$.\\
Thay vào ta được $%s t - %s t = %s \\Rightarrow %s t = %s \\Rightarrow t = %s$.\\
Vậy độ dài cạnh của hình vuông lớn là $a = %s \\cdot %s = %s\\text{ (cm)}$.'''
            % (m**2, n**2, m, n, m, n, hieu_cv, hieu_cv // 4,
               m, n, hieu_cv // 4, m - n, hieu_cv // 4, k, m, k, canh_lon)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(canh_lon)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
