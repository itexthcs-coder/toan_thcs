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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang20_p2_b3_c5_ds7(self):
    # Dạng 20 (Thực tế Thủy văn): Biểu đồ diễn biến mực nước lũ trên sông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bd1 = Decimal('9.5')
        bd2 = Decimal('10.5')
        bd3 = Decimal('11.5')

        n1 = bd1
        inc12 = Decimal('1.0') + Decimal(str(random.randint(1, 2))) * Decimal('0.1')
        n2 = n1 + inc12
        inc23 = inc12 + Decimal('0.2')
        n3 = n2 + inc23
        dec34 = Decimal('0.5') + Decimal(str(random.randint(1, 2))) * Decimal('0.1')
        n4 = n3 - dec34
        n5 = Decimal('10.0') + Decimal(str(random.randint(1, 3))) * Decimal('0.1')
        tong_rut = n3 - n5

        s1, s2, s3, s4, s5 = [str(v).replace('.', ',') for v in [n1, n2, n3, n4, n5]]
        s_inc12 = str(inc12).replace('.', ',')
        s_inc23 = str(inc23).replace('.', ',')
        s_rut = str(tong_rut).replace('.', ',')

        p_coords = [round(float(v - Decimal('9')) * 0.9, 2) for v in [n1, n2, n3, n4, n5]]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[->, line width=1pt] (0,0) -- (6.2,0) node[below] {Ngày};\n'
            '\\draw[->, line width=1pt] (0,0) -- (0,3.4) node[left] {Mực nước ($\\text{m}$)};\n'
            '\\foreach \\x in {1,2,3,4,5} { \\draw[line width=1pt] (\\x,0.08)--(\\x,-0.08) node[below] {$\\x$}; }\n'
            '\\foreach \\v/\\p in {9/0, 10/0.9, 11/1.8, 12/2.7} { \\draw[line width=1pt] (0.08,\\p)--(-0.08,\\p) node[left] {$\\v$}; \\draw[dashed, gray!50] (0,\\p)--(5.5,\\p); }\n'
            '\\coordinate (P1) at (1,%s);\\coordinate (P2) at (2,%s);\\coordinate (P3) at (3,%s);\\coordinate (P4) at (4,%s);\\coordinate (P5) at (5,%s);\n'
            '\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4)--(P5);\n'
            '\\fill (P1) circle (1pt) node[below right] {$%s$};\n'
            '\\fill (P2) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P3) circle (1pt) node[above] {$%s$};\n'
            '\\fill (P4) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (P5) circle (1pt) node[below right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (p_coords[0], p_coords[1], p_coords[2], p_coords[3], p_coords[4], s1, s2, s3, s4, s5)
        )

        noidungcauhoi = (
            'Trạm khí tượng thủy văn đo mực nước sông Hồng tại một trạm quan trắc trong $5$ ngày lũ (biết mức báo động I là $9,5\\text{ m}$; mức báo động II là $10,5\\text{ m}$; mức báo động III là $11,5\\text{ m}$) được biểu diễn bằng biểu đồ đoạn thẳng như sau:\\* %s'
            % (tikz)
        )

        da1_d = '\\True Mực nước sông vượt mức báo động III vào Ngày $3$ và đạt đỉnh lũ ở mức $%s\\text{ m}$' % (s3)
        da1_s = 'Mực nước sông đạt đỉnh lũ vào Ngày $4$ ở mức $%s\\text{ m}$' % (s4)
        lg1 = 'Quan sát biểu đồ, điểm cao nhất là tại Ngày $3$ với mực nước $%s\\text{ m} > 11,5\\text{ m}$ (vượt mức báo động III).' % (s3)

        da2_d = '\\True Tốc độ nước lên từ Ngày $2$ sang Ngày $3$ nhanh hơn tốc độ nước lên từ Ngày $1$ sang Ngày $2$'
        da2_s = 'Tốc độ nước lên từ Ngày $2$ sang Ngày $3$ chậm hơn tốc độ nước lên từ Ngày $1$ sang Ngày $2$'
        lg2 = 'Từ Ngày $1$ sang Ngày $2$, mực nước tăng $%s - %s = %s\\text{ m}$. Từ Ngày $2$ sang Ngày $3$, mực nước tăng $%s - %s = %s\\text{ m}$. Vì $%s > %s$ nên từ Ngày $2$ sang Ngày $3$ nước lên nhanh hơn.' % (s2, s1, s_inc12, s3, s2, s_inc23, s_inc23, s_inc12)

        da3_d = '\\True Vào Ngày $4$, mực nước sông vẫn cao hơn mức báo động II'
        da3_s = 'Vào Ngày $4$, mực nước sông đã rút xuống dưới mức báo động II'
        lg3 = 'Vào Ngày $4$, mực nước sông là $%s\\text{ m}$, vẫn lớn hơn mức báo động II ($10,5\\text{ m}$).' % (s4)

        da4_d = '\\True Tổng biên độ rút nước trong hai ngày cuối (từ Ngày $3$ đến Ngày $5$) là $%s\\text{ m}$' % (s_rut)
        da4_s = 'Tổng biên độ rút nước trong hai ngày cuối (từ Ngày $3$ đến Ngày $5$) là $%s\\text{ m}$' % (str(n3 - n4).replace('.', ','))
        lg4 = 'Từ đỉnh lũ Ngày $3$ ($%s\\text{ m}$) đến Ngày $5$ ($%s\\text{ m}$), mực nước đã rút tổng cộng $%s - %s = %s\\text{ m}$.' % (s3, s5, s3, s5, s_rut)

        def count_true(ans):
            return sum('\\True' in x for x in ans)

        while True:
            c1 = random.choice([da1_d, da1_s])
            c2 = random.choice([da2_d, da2_s])
            c3 = random.choice([da3_d, da3_s])
            c4 = random.choice([da4_d, da4_s])
            if 1 <= count_true([c1, c2, c3, c4]) <= 3:
                break

        comb = list(zip([c1, c2, c3, c4], [lg1, lg2, lg3, lg4]))
        random.shuffle(comb)
        ans_s, sol_s = zip(*comb)

        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn\n'
            '{' + str(ans_s[0]) + '}\n'
            '{' + str(ans_s[1]) + '}\n'
            '{' + str(ans_s[2]) + '}\n'
            '{' + str(ans_s[3]) + '}\n'
            '\\loigiai{\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item ' + str(sol_s[0]) + '\n'
            '\\item ' + str(sol_s[1]) + '\n'
            '\\item ' + str(sol_s[2]) + '\n'
            '\\item ' + str(sol_s[3]) + '\n'
            '\\end{enumEX}}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
