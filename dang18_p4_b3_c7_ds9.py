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


def bt_dang18_p4_b3_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n = random.choice([100, 150, 200])
        w = random.choice([Decimal('1.2'), Decimal('1.5'), Decimal('2.0')])
        pct_presets = [
            (18, 42, 26, 14),
            (16, 38, 30, 16),
            (14, 44, 28, 14),
            (20, 36, 28, 16),
            (12, 40, 32, 16),
            (22, 34, 26, 18),
        ]
        p = random.choice(pct_presets)
        c = [n * val // 100 for val in p]
        h = [Decimal(val) / Decimal(10) for val in p]
        s_area = [w * hi for hi in h]
        s_total = w * Decimal(10)
        h_sum = sum(h)

        noidungcauhoi = ('''Trên một hệ trục tọa độ của biểu đồ tần số tương đối ghép nhóm dạng cột biểu diễn tốc độ gió (đơn vị: $\\text{km/h}$) trong $%s$ giờ quan trắc:
\\begin{itemize}
\\item Trục ngang chia thành $4$ đoạn liên tiếp có độ dài đều bằng $%s\\text{ cm}$ ứng với $4$ nhóm: $[0; 10)$, $[10; 20)$, $[20; 30)$, $[30; 40)$.
\\item Trục đứng quy ước $1\\text{ cm}$ ứng với $10\\%%$ tần số tương đối.
\\end{itemize}
Biết rằng số giờ quan trắc thuộc $4$ nhóm trên lần lượt là $%s$ giờ, $%s$ giờ, $%s$ giờ và $%s$ giờ.\\\\
a) Tính chiều cao (đơn vị: $\\text{cm}$) của mỗi cột hình chữ nhật trên biểu đồ.\\\\
b) Tính diện tích của từng cột hình chữ nhật và tổng diện tích của cả $4$ cột trên biểu đồ. Giải thích tại sao tổng diện tích này không phụ thuộc vào cách phân chia tần số giữa các nhóm.''' % (
            n, fmt_vn(w), c[0], c[1], c[2], c[3]
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tần số tương đối của $4$ nhóm lần lượt là $%s\\%%$; $%s\\%%$; $%s\\%%$; $%s\\%%$. Vì $1\\text{ cm}$ ứng với $10\\%%$ nên chiều cao của $4$ cột trên biểu đồ lần lượt là:
$$h_1 = %s\\text{ cm}; \\quad h_2 = %s\\text{ cm}; \\quad h_3 = %s\\text{ cm}; \\quad h_4 = %s\\text{ cm}.$$
\\item Diện tích của từng cột hình chữ nhật (với đáy $%s\\text{ cm}$) lần lượt là:
\\begin{itemize}
\\item $S_1 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$;
\\item $S_2 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$;
\\item $S_3 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$;
\\item $S_4 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\end{itemize}
Tổng diện tích của cả $4$ cột là: $S = %s + %s + %s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Tổng diện tích này bằng $%s \\cdot (h_1 + h_2 + h_3 + h_4) = %s \\cdot \\dfrac{f_1 + f_2 + f_3 + f_4}{10} = %s \\cdot 10 = %s\\text{ (cm}^2\\text{)}$, luôn không đổi do tổng các tần số tương đối luôn bằng $100\\%%$.
\\end{enumEX}''' % (
            p[0], p[1], p[2], p[3],
            fmt_vn(h[0]), fmt_vn(h[1]), fmt_vn(h[2]), fmt_vn(h[3]),
            fmt_vn(w),
            fmt_vn(w), fmt_vn(h[0]), fmt_vn(s_area[0]),
            fmt_vn(w), fmt_vn(h[1]), fmt_vn(s_area[1]),
            fmt_vn(w), fmt_vn(h[2]), fmt_vn(s_area[2]),
            fmt_vn(w), fmt_vn(h[3]), fmt_vn(s_area[3]),
            fmt_vn(s_area[0]), fmt_vn(s_area[1]), fmt_vn(s_area[2]), fmt_vn(s_area[3]), fmt_vn(s_total),
            fmt_vn(w), fmt_vn(w), fmt_vn(w), fmt_vn(s_total)
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
