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

def bt_dang15_p3_b2_c5_hh6(self):
    # Dạng 15: Hình ngôi sao 4 cánh gồm hình vuông tâm O và 4 tam giác cân gắn lên 4 cạnh, tìm chiều cao cánh (TikZ)
    a = random.choice([4, 5, 6, 8, 10])
    h_x2 = random.choice([3, 4, 5, 6, 7, 8, 9, 10, 12, 15])
    # S = a^2 + 4 * (0.5 * a * h) = a^2 + 2*a*h = a^2 + a*h_x2 (luon nguyen!)
    h_dec = Decimal(h_x2) / Decimal(2)
    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    h_str = fmt(h_dec)
    s_sq = a * a
    s_tri4 = a * h_x2
    s_total = s_sq + s_tri4
    kq_str = h_str

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\fill[black!12] (-0.9,-0.9) rectangle (0.9,0.9);\n'
        '\\draw[line width=1pt, dashed] (-0.9,-0.9) rectangle (0.9,0.9);\n'
        '\\draw[line width=1pt] (-0.9,0.9)--(0,2.2)--(0.9,0.9)--(2.2,0)--(0.9,-0.9)--(0,-2.2)--(-0.9,-0.9)--(-2.2,0)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (0,0.9)--(0,2.2);\n'
        '\\fill (0,0) circle (1.2pt) node[below left] {$O$};\n'
        '\\node[right] at (0,1.55) {$h$};\n'
        '\\draw[<->, thin] (-0.9,-2.5)--(0.9,-2.5) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a)
    )

    noidungcauhoi = (
        'Một hình ngôi sao $4$ cánh nhận $O$ làm tâm đối xứng được tạo thành từ một hình vuông cạnh $%s\\text{ cm}$ ở chính giữa và $4$ tam giác cân bằng nhau gắn trên $4$ cạnh của hình vuông đó (như hình vẽ). Biết tổng diện tích của cả hình ngôi sao $4$ cánh bằng $%s\\text{ cm}^2$. Chiều cao $h$ của mỗi cánh tam giác bằng bao nhiêu xăng-ti-mét?\n%s'
        % (a, s_total, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    s_tri1 = Decimal(s_tri4) / Decimal(4)
    loigiai = (
        'Diện tích hình vuông ở chính giữa là: $%s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Tổng diện tích của $4$ cánh tam giác bằng nhau (do đối xứng quanh tâm $O$) là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Diện tích mỗi cánh tam giác là: $\\dfrac{%s}{4} = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Chiều cao $h$ tương ứng với đáy $%s\\text{ cm}$ của mỗi tam giác là: $h = \\dfrac{2 \\cdot %s}{%s} = %s\\text{ (cm)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (a, s_sq, s_total, s_sq, s_tri4, s_tri4, fmt(s_tri1), a, fmt(s_tri1), a, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
