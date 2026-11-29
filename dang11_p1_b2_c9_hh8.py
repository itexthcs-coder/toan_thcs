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

def bt_dang11_p1_b2_c9_hh8(self):
    # Dạng 11: Sắp xếp thứ tự cạnh từ bé đến lớn để lập tỉ số c.c.c
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo = [(3, 4, 5), (4, 5, 6), (5, 6, 7), (4, 6, 7)]
        a0, b0, c0 = random.choice(bo)
        k1, k2 = random.choice([(2, 3), (2, 5), (3, 4)])
        a, b, c = a0 * k1, b0 * k1, c0 * k1
        d, e, f = a0 * k2, b0 * k2, c0 * k2
        
        du = ['$\\Delta ABC \\backsim \\Delta DEF$']
        da = random.choice(du)
        
        s = [
            '$\\Delta ABC \\backsim \\Delta FED$',
            '$\\Delta ABC \\backsim \\Delta EFD$',
            '$\\Delta ABC \\backsim \\Delta DFE$',
            '$\\Delta ABC \\backsim \\Delta EDF$'
        ]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Cho $\\Delta ABC$ có độ dài các cạnh là $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$ và $\\Delta DEF$ có độ dài các cạnh là $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$. Biết $AB < BC < CA$ và $DE < EF < FD$. Cách viết kí hiệu đồng dạng nào sau đây đúng?'''
                         % (a, b, c, f, d, e))
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        bang_sx = ('''\\\\
    \\begin{center}
    \\begin{tabular}{|c|c|c|c|}
    \\hline
    \\textbf{Thứ tự cạnh} & \\textbf{Cạnh nhỏ nhất} & \\textbf{Cạnh trung bình} & \\textbf{Cạnh lớn nhất} \\\\
    \\hline
    $\\Delta ABC$ & $AB = %s\\text{ cm}$ & $BC = %s\\text{ cm}$ & $CA = %s\\text{ cm}$ \\\\
    \\hline
    $\\Delta DEF$ & $DE = %s\\text{ cm}$ & $EF = %s\\text{ cm}$ & $FD = %s\\text{ cm}$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}''' % (a, b, c, d, e, f))
        
        loigiai = ('''Sắp xếp độ dài các cạnh của hai tam giác theo thứ tự từ bé đến lớn:%s
    Lập tỉ số các cạnh tương ứng:\\\\
    $\\dfrac{AB}{DE} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{BC}{EF} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{CA}{FD} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
    Suy ra $\\dfrac{AB}{DE} = \\dfrac{BC}{EF} = \\dfrac{CA}{FD}$. Vậy $\\Delta ABC \\backsim \\Delta DEF$ (c.c.c).'''
                   % (bang_sx, a, d, k1, k2, b, e, k1, k2, c, f, k1, k2))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
