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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang1_p1_b3_c4_hh7(self):
    # Dạng 1: Nhận biết khái niệm góc xen giữa hai cạnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_dinh = [('A', 'B', 'C'), ('M', 'N', 'P'), ('D', 'E', 'F'), ('H', 'I', 'K'), ('P', 'Q', 'R')]
        A, B, C = random.choice(bo_dinh)
        
        chon_canh = random.choice([1, 2, 3])
        if chon_canh == 1:
            c1, c2 = A + B, A + C
            g_dung = '\\widehat{%s%s%s}' % (B, A, C)
            g_sai1 = '\\widehat{%s%s%s}' % (A, B, C)
            g_sai2 = '\\widehat{%s%s%s}' % (A, C, B)
            g_sai3 = '\\widehat{%s%s%s} \\text{ hoặc } \\widehat{%s%s%s}' % (B, A, C, A, B, C)
            dinh_chung = A
        elif chon_canh == 2:
            c1, c2 = B + A, B + C
            g_dung = '\\widehat{%s%s%s}' % (A, B, C)
            g_sai1 = '\\widehat{%s%s%s}' % (B, A, C)
            g_sai2 = '\\widehat{%s%s%s}' % (A, C, B)
            g_sai3 = '\\widehat{%s%s%s} \\text{ hoặc } \\widehat{%s%s%s}' % (A, B, C, A, C, B)
            dinh_chung = B
        else:
            c1, c2 = C + A, C + B
            g_dung = '\\widehat{%s%s%s}' % (A, C, B)
            g_sai1 = '\\widehat{%s%s%s}' % (B, A, C)
            g_sai2 = '\\widehat{%s%s%s}' % (A, B, C)
            g_sai3 = '\\widehat{%s%s%s} \\text{ hoặc } \\widehat{%s%s%s}' % (A, C, B, B, A, C)
            dinh_chung = C

        hinh_ve = (
            '\\begin{center}'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
            '\\coordinate (A) at (0,0);'
            '\\coordinate (B) at (3.2,0);'
            '\\coordinate (C) at (1.1,2.2);'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;'
            '\\fill (A) circle (1pt) node[below left] {$%s$};'
            '\\fill (B) circle (1pt) node[below right] {$%s$};'
            '\\fill (C) circle (1pt) node[above] {$%s$};'
            '\\end{tikzpicture}'
            '\\end{center}'
        ) % (A, B, C)

        du = ['$%s$' % g_dung]
        da = random.choice(du)
        s = ['$%s$' % g_sai1, '$%s$' % g_sai2, '$%s$' % g_sai3]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = (
            'Trong $\\triangle %s%s%s$, góc xen giữa hai cạnh $%s$ và $%s$ là góc nào?%s'
            % (A, B, C, c1, c2, hinh_ve)
        )
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = (
            'Trong $\\triangle %s%s%s$, hai cạnh $%s$ và $%s$ cùng xuất phát từ đỉnh $%s$.\\'
            'Do đó góc $%s$ (hay góc $%s$) được gọi là góc xen giữa hai cạnh $%s$ và $%s$.'
            % (A, B, C, c1, c2, dinh_chung, g_dung, dinh_chung, c1, c2)
        )

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \\n' +
               '\\begin{ex}\\n' +
               str(noidungcauhoi) + '\\n\\choice \\n' +
               '{' + str(list_1[1]) + '}\\n' +
               '{' + str(list_1[2]) + '}\\n' +
               '{' + str(list_1[3]) + '}\\n' +
               '{' + str(list_1[0]) + '}\\n' +
               '\\loigiai{' + str(loigiai) + '}\\n' +
               '\\end{ex}\\n \\end{minipage} \\n\\n')
    return content
