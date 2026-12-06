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

def bt_dang1_p3_b1_c2_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.randint(1, 9)
        b = random.randint(1, 9)
        digits = random.sample(range(1, 10), 5)
        chu_ki = ''.join(map(str, digits))
        n_pos = random.randint(2020, 2035)
        
        rem = (n_pos - 1) % 5
        idx = 4 if rem == 0 else rem - 1
        kq = digits[idx]
        kq_str = str(kq)
        
        thuong_val = (n_pos - 1) // 5
        du_val = (n_pos - 1) % 5
        if du_val == 0:
            ket_luan_vi_tri = 'phép chia hết nên chữ số cần tìm là chữ số cuối cùng của chu kì, tức là $%s$' % kq
        else:
            ket_luan_vi_tri = 'dư $%s$ nên chữ số cần tìm là chữ số thứ $%s$ của chu kì, tức là $%s$' % (du_val, du_val, kq)
            
        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Vị trí sau dấu phẩy & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ & $\\dots$ \\\\ \n'
            '\\hline\n'
            'Chữ số tương ứng & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $\\dots$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (b, digits[0], digits[1], digits[2], digits[3], digits[4])

        noidungcauhoi = (
            'Tìm chữ số thập phân thứ $%s$ sau dấu phẩy của số thập phân vô hạn tuần hoàn $x = %s,%s(%s)$.'
            % (n_pos, a, b, chu_ki)
        )
        
        loigiai = (
            'Ta có số $x = %s,%s(%s) = %s,%s%s%s\\dots$\\\\ '
            'Chữ số đứng ngay sau dấu phẩy (vị trí thứ $1$) là $%s$.\\\\ '
            'Ta lập bảng minh họa các chữ số ở phần thập phân như sau:%s\\\\ '
            'Từ vị trí thứ $2$ trở đi là sự lặp lại liên tiếp của chu kì $(%s)$ gồm $5$ chữ số.\\\\ '
            'Số vị trí tính từ vị trí thứ $2$ đến vị trí thứ $%s$ là: $%s - 1 = %s$ (vị trí).\\\\ '
            'Thực hiện phép chia có dư: $%s = 5 \\cdot %s + %s$.\\\\ '
            'Vì %s.\\\\ '
            'Vậy chữ số thập phân thứ $%s$ sau dấu phẩy của $x$ là $%s$.'
            % (a, b, chu_ki, a, b, chu_ki, chu_ki, b, bang_minh_hoa, chu_ki, n_pos, n_pos, n_pos - 1, n_pos - 1, thuong_val, du_val, ket_luan_vi_tri, n_pos, kq_str)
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
