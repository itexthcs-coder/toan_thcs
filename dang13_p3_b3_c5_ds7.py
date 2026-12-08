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

def fmt_num(val):
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    s = str(round(float(val), 4))
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang13_p3_b3_c5_ds7(self):
    # Dạng 13: Dự báo số liệu tương lai dựa trên quy luật cộng tuyến (thẳng hàng)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            nam1 = randint(2019, 2021)
            y1 = random.choice([10.5, 11.2, 12.4, 13.5, 14.2, 15.6])
            step = random.choice([2.5, 3.2, 3.5, 4.2, 4.5])
            y2 = round(y1 + step, 2)
            y3 = round(y1 + 2 * step, 2)
            y4 = round(y1 + 3 * step, 2)
            dt_fut = randint(2, 4)
            nam_fut = nam1 + 3 + dt_fut
            y_fut = round(y4 + dt_fut * step, 2)
            kq_str = fmt_num(y_fut)
            if len(kq_str) <= 4:
                break
        
        y1_s, y2_s, y3_s, y4_s = fmt_num(y1), fmt_num(y2), fmt_num(y3), fmt_num(y4)
        step_s = fmt_num(step)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt, ->] (0,0) -- (5.5,0) node[below] {Năm};\n'
            '\\draw[line width=1pt, ->] (0,0) -- (0,3.5) node[above] {Giá trị};\n'
            '\\draw[line width=1pt] (1,0) -- (1,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (2.1,0) -- (2.1,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (3.2,0) -- (3.2,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (4.3,0) -- (4.3,-0.08) node[below] {$%s$};\n'
            '\\draw[line width=1pt] (1,0.8) -- (2.1,1.5) -- (3.2,2.2) -- (4.3,2.9);\n'
            '\\fill (1,0.8) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (2.1,1.5) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (3.2,2.2) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (4.3,2.9) circle (1pt) node[above left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (nam1, nam1 + 1, nam1 + 2, nam1 + 3, y1_s, y2_s, y3_s, y4_s)
        )
        
        noidungcauhoi = (
            'Một biểu đồ đoạn thẳng biểu diễn $4$ điểm đầu tiên tại các năm $%s, %s, %s, %s$ cùng nằm trên một đường thẳng đi lên với các giá trị lần lượt là $%s; %s; %s; %s$ (như hình vẽ).\n%s\n'
            'Nếu giữ nguyên quy luật tăng này thì đến năm $%s$, giá trị tương ứng trên biểu đồ là bao nhiêu?'
            % (nam1, nam1 + 1, nam1 + 2, nam1 + 3, y1_s, y2_s, y3_s, y4_s, tikz, nam_fut)
        )
        dapan = '\\shortans[0]{$%s$}\n' % kq_str
        loigiai = (
            'Vì $4$ điểm đầu tiên cùng nằm trên một đường thẳng đi lên nên mỗi năm giá trị tăng thêm một lượng không đổi là:\\\\ '
            '$%s - %s = %s$.\\\\ '
            'Từ năm $%s$ đến năm $%s$ cách nhau số năm là: $%s - %s = %s$ (năm).\\\\ '
            'Vậy đến năm $%s$, giá trị tương ứng trên biểu đồ là:\\\\ '
            '$%s + %s \\cdot %s = %s$.'
            % (y2_s, y1_s, step_s, nam1 + 3, nam_fut, nam_fut, nam1 + 3, dt_fut,
               nam_fut, y4_s, dt_fut, step_s, kq_str)
        )
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
