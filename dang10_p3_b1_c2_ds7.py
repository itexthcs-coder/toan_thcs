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

def bt_dang10_p3_b1_c2_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ng = random.randint(2, 15)
        pm = random.randint(1, 8)
        val_str = '%s,%s' % (ng, pm)
        low_str = '%s,%s5' % (ng, pm - 1)
        high_str = '%s,%s5' % (ng, pm)
        
        int_low = ng
        int_high = ng + 1
        kq = int_low + int_high
        kq_str = str(kq)
        
        tikz_hinh = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (-4.5,0) -- (4.5,0);\n'
            '\\draw[line width=1pt] (-3.5,-0.1) -- (-3.5,0.1) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (-1.5,-0.1) -- (-1.5,0.1) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (0,-0.1) -- (0,0.1) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (1.5,-0.1) -- (1.5,0.1) node[above] {$%s$};\n'
            '\\draw[line width=1pt] (3.5,-0.1) -- (3.5,0.1) node[above] {$%s$};\n'
            '\\fill (-3.5,0) circle (1pt);\n'
            '\\fill (0,0) circle (1pt);\n'
            '\\fill (3.5,0) circle (1pt);\n'
            '\\draw[line width=1pt, <->] (-1.5,-0.6) -- (1.5,-0.6) node[midway, below] {Khoảng chứa $x$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (int_low, low_str, val_str, high_str, int_high)

        noidungcauhoi = (
            'Một số thập phân $x$ sau khi làm tròn với độ chính xác $0,05$ cho kết quả là $%s$. Tính tổng của hai số nguyên nằm ngay sát bên ngoài khoảng giá trị chứa $x$.'
            % val_str
        )
        
        loigiai = (
            'Làm tròn số $x$ với độ chính xác $0,05$ tức là làm tròn $x$ đến hàng phần mười.\\\\ '
            'Vì kết quả làm tròn đến hàng phần mười là $%s$ nên khoảng cách từ $x$ đến $%s$ nhỏ hơn hoặc bằng $0,05$.\\\\ '
            'Do đó ta có: $%s \\le x < %s$.\\\\ '
            'Ta biểu diễn khoảng chứa $x$ trên trục số:%s\\\\ '
            'Hai số nguyên nằm ngay sát bên ngoài khoảng trên là $%s$ và $%s$.\\\\ '
            'Vậy tổng cần tìm là: $%s + %s = %s$.'
            % (val_str, val_str, low_str, high_str, tikz_hinh, int_low, int_high, int_low, int_high, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
