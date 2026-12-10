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

def bt_dang17_p3_b2_c7_ds7(self):
    # Dạng 17: Bài toán thực tế - Quỹ đạo chuyển động nhảy cầu h(t) = -5t^2 + bt + c (Vận dụng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn nghiệm dương t1 là số thập phân 1 chữ số sao cho -5(t - t1)(t + t2) = -5t^2 + bt + c nguyên
        # Chọn t1 = 1.8 (t2 = 1 -> b = 4, c = 9), t1 = 1.6 (t2 = 1 -> b = 3, c = 8), t1 = 1.4 (t2 = 1 -> b = 2, c = 7), t1 = 2.2 (t2 = 1 -> b = 6, c = 11)
        configs = [
            (Decimal('1.4'), 2, 7),
            (Decimal('1.6'), 3, 8),
            (Decimal('1.8'), 4, 9),
            (Decimal('2.2'), 6, 11),
            (Decimal('2.4'), 7, 12)
        ]
        t_ans, b_val, c_val = random.choice(configs)
        kq_str = str(t_ans).replace('.', ',')
        
        # Tách nhân tử để giải thích rõ theo kiến thức lớp 7
        # -5t^2 + b*t + c = -5t^2 + 5t - t2*t + c = -5t(t - 1) - ... hoặc phân tích nhóm hạng tử:
        # -5t^2 + 5*t1*t - 5*t + c = -5t(t - t1) - 5(t - t1) = -5(t - t1)(t + 1)
        five_t1 = int(Decimal('5') * t_ans)
        
        tikz_code = (
            '\\begin{center}'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
            '\\coordinate (O) at (0,0);'
            '\\coordinate (X) at (5,0);'
            '\\coordinate (Y) at (0,3.5);'
            '\\coordinate (A) at (0,2.2);'
            '\\coordinate (B) at (1.2,2.2);'
            '\\coordinate (C) at (3.6,0);'
            '\\draw[line width=1pt, ->] (O)--(X) node[below] {$t$};'
            '\\draw[line width=1pt, ->] (O)--(Y) node[left] {$h$};'
            '\\draw[line width=1pt] (A)--(B);'
            '\\draw[line width=1pt, dashed] (B) .. controls (2.2,3.1) and (3.0,1.5) .. (C);'
            '\\fill (O) circle (1pt) node[below left] {$O$};'
            '\\fill (B) circle (1pt) node[above] {Ván bật};'
            '\\fill (C) circle (1pt) node[below] {Chạm nước};'
            '\\end{tikzpicture}'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Một vận động viên nhảy cầu thực hiện cú nhảy từ ván bật xuống hồ bơi. Độ cao $h$ (mét) của vận động viên so với mặt nước sau $t$ (giây) kể từ lúc bật nhảy được mô hình hóa bởi đa thức $h(t) = -5t^2 + %st + %s$. Hỏi sau bao nhiêu giây kể từ lúc bật nhảy thì vận động viên chạm mặt nước (tức là $h(t) = 0$)?%s'
            % (b_val, c_val, tikz_code)
        )
        
        loigiai = (
            'Vận động viên chạm mặt nước khi độ cao so với mặt nước bằng $0$, tức là $h(t) = 0$.\\\\ '
            'Ta có: $-5t^2 + %st + %s = 0$.\\\\ '
            'Phân tích vế trái bằng cách tách hạng tử, ta được:\\\\ '
            '$-5t^2 + %st - 5t + %s = 0$\\\\ '
            '$-5t(t - %s) - 5(t - %s) = 0$\\\\ '
            '$-5(t - %s)(t + 1) = 0$.\\\\ '
            'Suy ra $t - %s = 0$ hoặc $t + 1 = 0$, hay $t = %s$ hoặc $t = -1$.\\\\ '
            'Vì thời gian $t > 0$ nên ta nhận giá trị $t = %s$.\\\\ '
            'Vậy sau $%s$ giây kể từ lúc bật nhảy thì vận động viên chạm mặt nước.'
            % (b_val, c_val, five_t1, c_val, kq_str, kq_str, kq_str, kq_str, kq_str, kq_str, kq_str)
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
