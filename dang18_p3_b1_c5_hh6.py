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

def bt_dang18_p3_b1_c5_hh6(self):
    # Dạng 18: Bài toán thực tế tính diện tích phần nền lát gạch xung quanh thảm hoa văn hình thoi đối xứng (TikZ)
    # Chon d1, d2 de dt_tham = (d1*d2)/2 va nen phong sao cho dt_nen_con nam trong [2,5..9,75] hoac so nguyen <= 999!
    # Hay tinh dien tich tham hinh thoi bang m^2 nam trong [1,5..9,9]:
    # Vi du d1_x10 in [25, 32, 35, 36, 42, 45], d2_x10 in [16, 20, 24, 28, 30] -> d1*d2/2 <= 9.9!
    cap = random.choice([(25, 24), (35, 24), (45, 24), (35, 32), (45, 36), (32, 25), (36, 25), (42, 25), (45, 28)])
    d1_x10, d2_x10 = cap
    dai = 6
    rong = 4
    dt_tham_x100 = (d1_x10 * d2_x10) // 2  # chia het cho 10 -> ra 1 hoac 2 chu so thap phan <= 9,99!

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    d1_str = fmt(Decimal(d1_x10) / Decimal(10))
    d2_str = fmt(Decimal(d2_x10) / Decimal(10))
    dt_str = fmt(Decimal(dt_tham_x100) / Decimal(100))
    kq_str = dt_str

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-2.6,-1.6) rectangle (2.6,1.6);\n'
        '\\fill[black!15] (-1.6,0)--(0,1.0)--(1.6,0)--(0,-1.0)--cycle;\n'
        '\\draw[line width=1pt] (-1.6,0)--(0,1.0)--(1.6,0)--(0,-1.0)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (-2.8,0)--(2.8,0) node[right] {$d_1$};\n'
        '\\draw[line width=0.8pt, dashed] (0,-1.8)--(0,1.8) node[above] {$d_2$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một sảnh phòng hình chữ nhật kích thước $%s\\text{ m} \\times %s\\text{ m}$ có hai trục đối xứng $d_1, d_2$. Người ta trải ở chính giữa phòng một tấm thảm hình thoi nhận $d_1$ và $d_2$ làm hai trục đối xứng, biết hai đường chéo của thảm nằm trên $d_1$ và $d_2$ có độ dài lần lượt là $%s\\text{ m}$ và $%s\\text{ m}$ (như hình vẽ). Diện tích của tấm thảm hình thoi đó bằng bao nhiêu mét vuông?\n%s'
        % (dai, rong, d1_str, d2_str, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Hai trục đối xứng $d_1$ và $d_2$ của hình chữ nhật vuông góc với nhau nên hai đường chéo của tấm thảm hình thoi có độ dài là $%s\\text{ m}$ và $%s\\text{ m}$.\\\\'
        'Diện tích tấm thảm hình thoi là: $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (d1_str, d2_str, d1_str, d2_str, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
