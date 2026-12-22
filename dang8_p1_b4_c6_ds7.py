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

def bt_dang8_p1_b4_c6_ds7(self):
    # Dạng 8: Phân biệt công thức tỉ lệ thuận và tỉ lệ nghịch
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    vx, vy = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    k1, k2, k3, k4 = random.sample([i for i in range(-9, 10) if i not in [0, 1, -1]], 4)

    if dang == '1':
        da = '$%s = %s%s$' % (vy, k1, vx)
        s = [
            '$%s = \\frac{%s}{%s}$' % (vy, k2, vx),
            '$%s%s = %s$' % (vx, vy, k3),
            '$%s = \\frac{%s}{%s}$' % (vx, k4, vy)
        ]
        random.shuffle(s)
        das1, das2, das3 = s

        noidungcauhoi = ('Trong các công thức sau, công thức nào mô tả $%s$ tỉ lệ thuận với $%s$ (\\textbf{không} phải tỉ lệ nghịch)?' % (vy, vx))

        da_d = '\\True ' + str(da)
        list_1 = [da_d, das1, das2, das3]
        random.shuffle(list_1)

        loigiai = ('- Công thức $%s = %s%s$ có dạng $%s = k%s$ ($k = %s \\neq 0$) nên mô tả đại lượng $%s$ tỉ lệ thuận với $%s$.\\\\\n'
                   '- Các công thức $%s = \\frac{%s}{%s}$, $%s%s = %s$ và $%s = \\frac{%s}{%s}$ đều biểu diễn mối quan hệ hai đại lượng $%s$ và $%s$ tỉ lệ nghịch với nhau.\\\\\n'
                   'Vậy công thức cần tìm là $%s = %s%s$.'
                   % (vy, k1, vx, vy, vx, k1, vy, vx, vy, k2, vx, vx, vy, k3, vx, k4, vy, vx, vy, vy, k1, vx))
    else:
        if random.choice([True, False]):
            da = '$%s = \\frac{%s}{%s}$' % (vy, k1, vx)
            da_note = '$%s = \\frac{%s}{%s}$ có dạng $%s = \\frac{a}{%s}$ ($a = %s \\neq 0$)' % (vy, k1, vx, vy, vx, k1)
        else:
            da = '$%s%s = %s$' % (vx, vy, k1)
            da_note = '$%s%s = %s$ có dạng $%s%s = a$ ($a = %s \\neq 0$)' % (vx, vy, k1, vx, vy, k1)

        s = [
            '$%s = %s%s$' % (vy, k2, vx),
            '$%s = %s%s$' % (vx, k3, vy),
            '$\\frac{%s}{%s} = %s$' % (vy, vx, k4)
        ]
        random.shuffle(s)
        das1, das2, das3 = s

        noidungcauhoi = ('Trong các công thức sau, công thức nào mô tả $%s$ tỉ lệ nghịch với $%s$ (\\textbf{không} phải tỉ lệ thuận)?' % (vy, vx))

        da_d = '\\True ' + str(da)
        list_1 = [da_d, das1, das2, das3]
        random.shuffle(list_1)

        loigiai = ('- Công thức %s nên mô tả đại lượng $%s$ tỉ lệ nghịch với $%s$.\\\\\n'
                   '- Các công thức $%s = %s%s$, $%s = %s%s$ và $\\frac{%s}{%s} = %s$ đều biểu diễn mối quan hệ hai đại lượng $%s$ và $%s$ tỉ lệ thuận với nhau.\\\\\n'
                   'Vậy công thức cần tìm là %s.'
                   % (da_note, vy, vx, vy, k2, vx, vx, k3, vy, vy, vx, k4, vx, vy, da))
        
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
