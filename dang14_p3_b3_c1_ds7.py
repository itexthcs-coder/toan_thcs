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

def bt_dang14_p3_b3_c1_ds7(self):
    # Dạng 14: Tìm quy luật số mũ của dãy lũy thừa (có bảng tabular minh họa)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        co_so = random.choice([2, 3, 5])
        m0 = random.randint(1, 3)
        # Quy luật số mũ: m_1 = m0, m_2 = m0 + 1, m_3 = m0 + 1 + 2, ..., m_k = m0 + (k-1)*k/2
        m_list = [m0 + i * (i - 1) // 2 for i in range(1, 10)]
        target_idx = random.randint(7, 9)
        ans_exp = m_list[target_idx - 1]
        
        noidungcauhoi = ('''Cho dãy các lũy thừa của $%s$ được viết theo quy luật ở bảng sau:\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|c|c|}
\\hline
Số hạng thứ $1$ & Số hạng thứ $2$ & Số hạng thứ $3$ & Số hạng thứ $4$ & Số hạng thứ $5$ & $\\dots$ & Số hạng thứ $%s$ \\\\
\\hline
$%s^{%s}$ & $%s^{%s}$ & $%s^{%s}$ & $%s^{%s}$ & $%s^{%s}$ & $\\dots$ & $?$ \\\\
\\hline
\\end{tabular}
\\end{center}
Hỏi số hạng thứ $%s$ của dãy có số mũ bằng bao nhiêu?'''
                         % (co_so, target_idx,
                            co_so, m_list[0], co_so, m_list[1], co_so, m_list[2], co_so, m_list[3], co_so, m_list[4],
                            target_idx))
        
        dapan = '\n\\shortans[0]{$%s$}\n' % (str(ans_exp))
        
        loigiai = ('''Xét dãy số mũ của các lũy thừa trong bảng: $%s; \\, %s; \\, %s; \\, %s; \\, %s; \\dots$\\*
Ta nhận thấy quy luật tăng của số mũ như sau:\\*
- Số mũ thứ $1$ là $%s$.\\*
- Số mũ thứ $2$ là $%s + 1 = %s$.\\*
- Số mũ thứ $3$ là $%s + 2 = %s$.\\*
- Số mũ thứ $4$ là $%s + 3 = %s$.\\*
- Số mũ thứ $5$ là $%s + 4 = %s$.\\*
Tiếp tục quy luật này:\\*
- Số mũ thứ $6$ là $%s + 5 = %s$.\\*
- Số mũ thứ $7$ là $%s + 6 = %s$.'''
                   % (m_list[0], m_list[1], m_list[2], m_list[3], m_list[4],
                      m_list[0],
                      m_list[0], m_list[1],
                      m_list[1], m_list[2],
                      m_list[2], m_list[3],
                      m_list[3], m_list[4],
                      m_list[4], m_list[5],
                      m_list[5], m_list[6]))
        if target_idx >= 8:
            loigiai += ('\\*
- Số mũ thứ $8$ là $%s + 7 = %s$.' % (m_list[6], m_list[7]))
        if target_idx == 9:
            loigiai += ('\\*
- Số mũ thứ $9$ là $%s + 8 = %s$.' % (m_list[7], m_list[8]))
        loigiai += ('\\*
Vậy số hạng thứ $%s$ có số mũ bằng $%s$.' % (target_idx, ans_exp))
                   
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
