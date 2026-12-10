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

def bt_dang20_p3_b3_c7_ds7(self):
    # Dạng 20: Bài toán thực tế Tài chính - Tổng tiền tiết kiệm sau n tuần A(x) + B(x)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        init_a = random.choice([150, 200, 250, 300])
        init_b = random.choice([300, 350, 400, 450])
        weeks = random.choice([8, 10, 12])
        x_ans = random.choice([20, 30, 40, 50, 60])
        
        # A(x) = weeks*x + init_a
        # B(x) = weeks*(0.5x) + init_b = (weeks//2)*x + init_b
        coef_b = weeks // 2
        sum_coef = weeks + coef_b
        sum_init = init_a + init_b
        total_money = sum_coef * x_ans + sum_init
        
        noidungcauhoi = ('''Hai anh em An và Bình cùng bắt đầu bỏ ống heo tiết kiệm. Ban đầu, An có sẵn $%s$ nghìn đồng và mỗi tuần bỏ thêm $x$ nghìn đồng. Bình ban đầu có sẵn $%s$ nghìn đồng nhưng mỗi tuần chỉ bỏ thêm $0,5x$ nghìn đồng. Gọi $A(x)$ và $B(x)$ lần lượt là đa thức biểu thị tổng số tiền (nghìn đồng) của An và Bình có được sau $%s$ tuần. Biết sau $%s$ tuần, tổng số tiền của cả hai anh em là $A(x) + B(x) = %s$ nghìn đồng. Tính số tiền $x$ (nghìn đồng) mà An bỏ ống heo mỗi tuần.'''
                         % (init_a, init_b, weeks, weeks, total_money))
        
        loigiai = ('''Sau $%s$ tuần tiết kiệm, ta lập được các đa thức biểu thị số tiền của mỗi người:\\\\
- Tổng số tiền của An sau $%s$ tuần là: $A(x) = %sx + %s$ (nghìn đồng).\\\\
- Tổng số tiền của Bình sau $%s$ tuần là: $B(x) = %s \\cdot 0,5x + %s = %sx + %s$ (nghìn đồng).\\\\
Đa thức biểu thị tổng số tiền của cả hai anh em sau $%s$ tuần là:\\\\
$A(x) + B(x) = (%sx + %s) + (%sx + %s) = (%s + %s)x + (%s + %s) = %sx + %s$.\\\\
Theo đề bài, tổng số tiền của cả hai anh em bằng $%s$ nghìn đồng nên ta có:\\\\
$%sx + %s = %s \\Leftrightarrow %sx = %s - %s = %s \\Leftrightarrow x = %s : %s = %s$.\\\\
Vậy mỗi tuần An bỏ ống heo $x = %s$ nghìn đồng.'''
                   % (weeks,
                      weeks, weeks, init_a,
                      weeks, weeks, init_b, coef_b, init_b,
                      weeks, weeks, init_a, coef_b, init_b, weeks, coef_b, init_a, init_b, sum_coef, sum_init,
                      total_money,
                      sum_coef, sum_init, total_money, sum_coef, total_money, sum_init,
                      total_money - sum_init, total_money - sum_init, sum_coef, x_ans, x_ans))
        
        dapan = '\\shortans[0]{$%s$}\n' % str(x_ans)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
