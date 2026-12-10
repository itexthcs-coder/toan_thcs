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

def bt_dang19_p3_b2_c7_ds7(self):
    # Dạng 19: Bài toán thực tế - Hai vòi nước chảy vào bể, tìm hệ số tự do b (Vận dụng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v_san = random.choice([12, 15, 18, 20, 24])
        q1 = random.choice([10, 12, 14, 16])
        q2 = random.choice([15, 18, 20, 22])
        t_them = random.choice([2, 3])
        
        a_val = q1 + q2
        b_val = v_san + q2 * t_them
        kq_str = str(b_val)
        
        tikz_code = (
            '\\begin{center}'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
            '\\coordinate (A) at (0,0);'
            '\\coordinate (B) at (4,0);'
            '\\coordinate (C) at (4,2.4);'
            '\\coordinate (D) at (0,2.4);'
            '\\coordinate (M) at (0,0.8);'
            '\\coordinate (N) at (4,0.8);'
            '\\draw[line width=1pt] (D)--(A)--(B)--(C);'
            '\\draw[line width=1pt, dashed] (M)--(N);'
            '\\draw[line width=1pt, ->] (1.2,3.0)--(1.2,2.1) node[above right] {Vòi 1};'
            '\\draw[line width=1pt, ->] (2.8,3.0)--(2.8,2.1) node[above right] {Vòi 2};'
            '\\fill (A) circle (1pt);'
            '\\fill (B) circle (1pt);'
            '\\node at (2,0.4) {Nước có sẵn: $%s\\text{ m}^3$};'
            '\\end{tikzpicture}'
            '\\end{center}'
            % (v_san)
        )
        
        noidungcauhoi = (
            'Một bể bơi hình hộp chữ nhật đang chứa sẵn $%s\\text{ m}^3$ nước. Người ta mở đồng thời hai vòi cấp nước: vòi thứ nhất chảy vào mỗi giờ được $%s\\text{ m}^3$, vòi thứ hai chảy vào mỗi giờ được $%s\\text{ m}^3$. Sau $x$ giờ mở cả hai vòi, người ta khóa vòi thứ nhất và để vòi thứ hai chảy thêm $%s$ giờ nữa thì bể đầy. Biết đa thức biểu thị dung tích toàn phần của bể (tính theo $\\text{m}^3$) là $V(x) = ax + b$. Tìm giá trị của $b$.%s'
            % (v_san, q1, q2, t_them, tikz_code)
        )
        
        loigiai = (
            'Lượng nước cả hai vòi chảy vào bể trong $x$ giờ đầu là: $(%s + %s)x = %sx$ ($\\text{m}^3$).\\\\ '
            'Lượng nước vòi thứ hai chảy thêm trong $%s$ giờ sau là: $%s \\cdot %s = %s$ ($\\text{m}^3$).\\\\ '
            'Cộng thêm $%s\\text{ m}^3$ nước có sẵn trong bể, đa thức biểu thị dung tích toàn phần của bể là:\\\\ '
            '$V(x) = %sx + %s + %s = %sx + %s$ ($\\text{m}^3$).\\\\ '
            'Đối chiếu với dạng $V(x) = ax + b$, ta tìm được hệ số tự do là $b = %s$.'
            % (q1, q2, a_val, t_them, q2, t_them, q2 * t_them, v_san, a_val, q2 * t_them, v_san, a_val, b_val, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
        
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
