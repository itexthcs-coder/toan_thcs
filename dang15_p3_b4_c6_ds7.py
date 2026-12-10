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

def bt_dang15_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 15: Tìm giá trị tham số m để biểu thức xác định quan hệ tỉ lệ nghịch
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x0 = random.choice([-4, -3, -2, -1.5, -2.5, 2, 3, 4, 1.5, 2.5])
            y0 = random.choice([-6, -4, -3, -2, 2, 3, 4, 6])
            tich_xy = x0 * y0
            if isinstance(tich_xy, float) and tich_xy.is_integer():
                tich_xy = int(tich_xy)
            if not isinstance(tich_xy, int) or tich_xy == 0:
                continue
            he_so_m = random.choice([2, 4])
            m_val = random.choice([1.5, 2.5, 3.5, 4.5, 5.5, -1.5, -2.5, 3, 4, 5, -2, -3])
            hang_so_b = random.randint(1, 9)
            ve_trai_he_so = he_so_m * m_val - hang_so_b
            if ve_trai_he_so == 0:
                continue
            vp_c = ve_trai_he_so * tich_xy
            if isinstance(vp_c, float) and vp_c.is_integer():
                vp_c = int(vp_c)
            if isinstance(vp_c, int) and -200 <= vp_c <= 200:
                kq_str = fmt_num(m_val)
                if len(kq_str) <= 4:
                    break

        x0_str = fmt_num(x0)
        y0_str = fmt_num(y0)
        tich_str = fmt_num(tich_xy)
        dk_m = fmt_num(hang_so_b / he_so_m)

        tabular_info = '''\\begin{center}
\\begin{tabular}{|c|c|}
\\hline
Công thức liên hệ & $(%sm - %s)x \\cdot y = %s$ ($m \\neq %s$) \\\\
\\hline
Cặp giá trị tương ứng & $x = %s$; $y = %s$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (he_so_m, hang_so_b, vp_c, dk_m, x0_str, y0_str)

        noidungcauhoi = ('''Cho hai đại lượng $x$ và $y$ liên hệ với nhau bởi công thức $(%sm - %s)x \\cdot y = %s$ (với $m \\neq %s$). Tìm giá trị của $m$ để khi $x = %s$ thì $y = %s$.%s'''
                         % (he_so_m, hang_so_b, vp_c, dk_m, x0_str, y0_str, tabular_info))

        loigiai = ('''Thay $x = %s$ và $y = %s$ vào công thức $(%sm - %s)x \\cdot y = %s$, ta được:\\\\
$(%sm - %s) \\cdot (%s) \\cdot (%s) = %s$\\\\
$\\Leftrightarrow (%sm - %s) \\cdot (%s) = %s$\\\\
$\\Leftrightarrow %sm - %s = \\dfrac{%s}{%s} = %s$\\\\
$\\Leftrightarrow %sm = %s + %s = %s$\\\\
$\\Leftrightarrow m = %s$ (thỏa mãn điều kiện $m \\neq %s$).\\\\
Vậy giá trị của $m$ cần tìm là $%s$.'''
                   % (x0_str, y0_str, he_so_m, hang_so_b, vp_c,
                      he_so_m, hang_so_b, x0_str, y0_str, vp_c,
                      he_so_m, hang_so_b, tich_str, vp_c,
                      he_so_m, hang_so_b, vp_c, tich_str, fmt_num(ve_trai_he_so),
                      he_so_m, fmt_num(ve_trai_he_so), hang_so_b, fmt_num(he_so_m * m_val),
                      kq_str, dk_m, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    # Xuất câu trắc nghiệm trả lời ngắn chuẩn @sa
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
