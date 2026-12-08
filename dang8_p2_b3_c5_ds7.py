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

def bt_dang8_p2_b3_c5_ds7(self):
    # Dạng 8: Biểu đồ đoạn thẳng cho dãy số xác định bởi công thức chẵn - lẻ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([2, 3])
        b = random.randint(2, 5)
        c = random.randint(14, 18)
        vals = []
        for xv in range(1, 7):
            if xv % 2 == 1:
                vals.append(a * xv + b)
            else:
                vals.append(c - xv)
        ymax = max(vals)
        xmax = vals.index(ymax) + 1
        inc_23 = vals[2] - vals[1]
        inc_45 = vals[4] - vals[3]
        tong = sum(vals)

        noidungcauhoi = (
            'Cho biểu đồ đoạn thẳng biểu diễn đại lượng $y$ theo biến $x \\in \\{1; 2; 3; 4; 5; 6\\}$. Biết rằng với mọi $x$ lẻ thì $y = %sx + %s$, còn với mọi $x$ chẵn thì $y = %s - x$.'
            % (a, b, c)
        )

        da1_d = '\\True Điểm cao nhất trên biểu đồ có tọa độ là $(%s; %s)$' % (xmax, ymax)
        da1_s = 'Điểm cao nhất trên biểu đồ có tọa độ là $(6; %s)$' % (vals[5])
        lg1 = 'Tính giá trị $y$ tại từng mốc $x$: $y(1) = %s$; $y(2) = %s$; $y(3) = %s$; $y(4) = %s$; $y(5) = %s$; $y(6) = %s$. Vậy điểm cao nhất là $(%s; %s)$.' % (vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], xmax, ymax)

        da2_d = '\\True Từ $x = 1$ đến $x = 6$, đường gấp khúc có xu hướng tăng giảm xen kẽ'
        da2_s = 'Từ $x = 1$ đến $x = 6$, đường gấp khúc luôn có xu hướng đi lên'
        lg2 = 'Dãy giá trị của $y$ là $%s; %s; %s; %s; %s; %s$ nên đường gấp khúc có sự biến động tăng giảm xen kẽ.' % (vals[0], vals[1], vals[2], vals[3], vals[4], vals[5])

        da3_d = '\\True Hiệu tung độ giữa điểm ứng với $x = 5$ và $x = 4$ lớn hơn hiệu tung độ giữa điểm ứng với $x = 3$ và $x = 2$ là $%s$ đơn vị' % (inc_45 - inc_23)
        da3_s = 'Đoạn thẳng nối điểm ứng với $x = 4$ và $x = 5$ có mức tăng bằng với đoạn thẳng nối điểm ứng với $x = 2$ và $x = 3$'
        lg3 = 'Ta có $y(5) - y(4) = %s - %s = %s$ và $y(3) - y(2) = %s - %s = %s$. Chênh lệch mức tăng là $%s - (%s) = %s$ đơn vị.' % (vals[4], vals[3], inc_45, vals[2], vals[1], inc_23, inc_45, inc_23, inc_45 - inc_23)

        da4_d = '\\True Tổng giá trị của tất cả $6$ điểm dữ liệu trên biểu đồ bằng $%s$' % (tong)
        da4_s = 'Tổng giá trị của tất cả $6$ điểm dữ liệu trên biểu đồ bằng $%s$' % (tong + 6)
        lg4 = 'Tổng giá trị của $6$ điểm dữ liệu là $%s + %s + %s + %s + %s + %s = %s$.' % (vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], tong)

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
