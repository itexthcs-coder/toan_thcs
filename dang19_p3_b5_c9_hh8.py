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


def bt_dang19_p3_b5_c9_hh8(self):
    # Dạng 19: Ứng dụng thực tế - Tính chiều dài bóng người dưới ánh đèn đường
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # H_den / h_nguoi = m / n; bong = n * k, khoang_cach = (m - n) * k
        m = random.randint(4, 6)
        n = 1
        t = Decimal(random.randint(15, 18)) / Decimal(10)
        h_nguoi = t
        h_den = Decimal(m) * t
        bong = Decimal(random.randint(10, 16)) / Decimal(10)
        kc = Decimal(m - 1) * bong
        
        h_den_s = str(h_den).replace('.', ',')
        h_nguoi_s = str(h_nguoi).replace('.', ',')
        kc_s = str(kc).replace('.', ',')
        bong_s = str(bong).replace('.', ',')
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3.5);\n'
            '\\coordinate (C) at (3.2,0);\n'
            '\\coordinate (D) at (3.2,0.875);\n'
            '\\coordinate (E) at (4.27,0);\n'
            '\\draw[line width=1pt] (B)--(A)--(E)--cycle (C)--(D);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Một cột đèn đường cao $%s\\text{ m}$ chiếu sáng vào ban đêm. Một người cao $%s\\text{ m}$ đứng cách chân cột đèn $%s\\text{ m}$. Tính độ dài bóng của người đó in trên mặt đất phẳng (đơn vị: m).%s'''
            % (h_den_s, h_nguoi_s, kc_s, hinhve)
        )
        
        loigiai = (
            '''Gọi $AB = %s\\text{ m}$ là chiều cao cột đèn, $CD = %s\\text{ m}$ là chiều cao của người, $AC = %s\\text{ m}$ là khoảng cách từ người đến chân cột đèn và $CE = x$ (m, $x > 0$) là độ dài bóng của người trên mặt đất.\\
Vì cột đèn và người cùng vuông góc với mặt đất nên $CD // AB$, suy ra $\\triangle ECD \\backsim \\triangle EAB$.\\
Ta có tỉ số đồng dạng $\\dfrac{EC}{EA} = \\dfrac{CD}{AB} \\Rightarrow \\dfrac{x}{x + %s} = \\dfrac{%s}{%s} = \\dfrac{1}{%s}$.\\
Suy ra $%s x = x + %s \\Rightarrow %s x = %s \\Rightarrow x = %s\\text{ (m)}$.\\
Vậy độ dài bóng của người đó in trên mặt đất là $%s\\text{ m}$.'''
            % (h_den_s, h_nguoi_s, kc_s, kc_s, h_nguoi_s, h_den_s, m, m, kc_s, m - 1, kc_s, bong_s, bong_s)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(bong_s)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
