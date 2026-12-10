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
from mpl_toolkits.mplot3d import Axes3D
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

def bt_dang4_p1_b4_c6_ds7(self):
    # Dạng 4: Nhận biết hai đại lượng tỉ lệ nghịch qua bảng giá trị
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = random.choice([
            (20, [2, 4, 5]),
            (24, [2, 3, 4]),
            (30, [2, 3, 5]),
            (36, [3, 4, 6]),
            (40, [2, 4, 5]),
            (60, [3, 4, 5])
        ])
        a, xs = bo_so
        ys = [a // val for val in xs]
        
        bang_dung = (
            '\\begin{tabular}{|c|c|c|c|} \\hline '
            '$x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '$y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '\\end{tabular}' % (xs[0], xs[1], xs[2], ys[0], ys[1], ys[2])
        )
        
        k_thuan = random.choice([2, 3])
        ys_s1 = [k_thuan * val for val in xs]
        bang_s1 = (
            '\\begin{tabular}{|c|c|c|c|} \\hline '
            '$x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '$y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '\\end{tabular}' % (xs[0], xs[1], xs[2], ys_s1[0], ys_s1[1], ys_s1[2])
        )
        
        tong = a
        ys_s2 = [tong - val for val in xs]
        bang_s2 = (
            '\\begin{tabular}{|c|c|c|c|} \\hline '
            '$x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '$y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '\\end{tabular}' % (xs[0], xs[1], xs[2], ys_s2[0], ys_s2[1], ys_s2[2])
        )
        
        ys_s3 = [ys[0], ys[1], ys[2] + 2]
        bang_s3 = (
            '\\begin{tabular}{|c|c|c|c|} \\hline '
            '$x$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '$y$ & $%s$ & $%s$ & $%s$ \\\\ \\hline '
            '\\end{tabular}' % (xs[0], xs[1], xs[2], ys_s3[0], ys_s3[1], ys_s3[2])
        )
        
        da = bang_dung
        s = [bang_s1, bang_s2, bang_s3]
        
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)
        
        noidungcauhoi = ('''Bảng giá trị nào dưới đây cho thấy hai đại lượng $x$ và $y$ tỉ lệ nghịch với nhau?''')
        
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        
        loigiai = ('''Hai đại lượng $x$ và $y$ tỉ lệ nghịch với nhau khi tích các giá trị tương ứng của chúng luôn không đổi ($x_1 y_1 = x_2 y_2 = x_3 y_3 = a \\neq 0$).\\\\
    Xét bảng giá trị đúng, ta có:\\\\
    $%s \\cdot %s = %s \\cdot %s = %s \\cdot %s = %s$.\\\\
    Do tích các giá trị tương ứng luôn bằng $%s$ nên hai đại lượng $x$ và $y$ ở bảng này tỉ lệ nghịch với nhau.'''
                   % (xs[0], ys[0], xs[1], ys[1], xs[2], ys[2], a, a))
        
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
