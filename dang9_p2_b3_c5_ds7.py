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

def bt_dang9_p2_b3_c5_ds7(self):
    # Dạng 9: Bài toán suy luận cực trị và điều kiện nguyên trên đường gấp khúc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        y_start = random.choice([6, 8, 10])
        diff_total = random.choice([10, 12, 14])
        y_end = y_start + diff_total
        a_min = (diff_total + 2) // 2
        ymax_b2 = y_end + 2
        b_test = 4
        a_test = (diff_total + b_test) // 2
        y3_min = y_start - b_test

        noidungcauhoi = (
            'Một dãy số liệu gồm $5$ giá trị nguyên dương được biểu diễn trên biểu đồ đoạn thẳng. Biết giá trị đầu tiên là $%s$, giá trị cuối cùng là $%s$. Trong $4$ đoạn thẳng nối các điểm liên tiếp, có đúng $2$ đoạn đi lên (mỗi đoạn tăng $a$ đơn vị), $1$ đoạn nằm ngang và $1$ đoạn đi xuống (giảm $b$ đơn vị), với $a, b$ là các số nguyên dương và $b < 5$.'
            % (y_start, y_end)
        )

        da1_d = '\\True Ta luôn có phương trình liên hệ $2a - b = %s$' % (diff_total)
        da1_s = 'Ta luôn có phương trình liên hệ $2a + b = %s$' % (diff_total)
        lg1 = 'Tổng độ thay đổi từ điểm đầu đến điểm cuối là $a + a + 0 - b = %s - %s \\Leftrightarrow 2a - b = %s$.' % (y_end, y_start, diff_total)

        da2_d = '\\True Giá trị nhỏ nhất có thể của $a$ là $%s$' % (a_min)
        da2_s = 'Giá trị nhỏ nhất có thể của $a$ là $%s$' % (a_min - 1)
        lg2 = 'Vì $2a = %s + b$ chia hết cho $2$ và $%s$ chẵn nên $b$ phải là số nguyên dương chẵn nhỏ hơn $5$, tức là $b \\in \\{2; 4\\}$. Với $b = 2$, ta được giá trị nhỏ nhất của $a$ là $\\dfrac{%s + 2}{2} = %s$.' % (diff_total, diff_total, diff_total, a_min)

        da3_d = '\\True Nếu $b = 2$ thì giá trị lớn nhất có thể xuất hiện trên biểu đồ là $%s$' % (ymax_b2)
        da3_s = 'Nếu $b = 2$ thì giá trị lớn nhất trên biểu đồ luôn bằng $%s$' % (y_end)
        lg3 = 'Khi $b = 2$ thì $a = %s$. Nếu hai đoạn đi lên diễn ra trước (đạt tới $%s + %s + %s = %s$), sau đó mới nằm ngang và giảm $2$ đơn vị về $%s$ thì giá trị lớn nhất là $%s$.' % (a_min, y_start, a_min, a_min, ymax_b2, y_end, ymax_b2)

        da4_d = '\\True Có thể xảy ra trường hợp giá trị ở mốc thứ $3$ bằng $%s$ (nhỏ hơn giá trị đầu tiên)' % (y3_min)
        da4_s = 'Không tồn tại trường hợp nào mà giá trị ở mốc thứ $3$ nhỏ hơn $%s$' % (y_start)
        lg4 = 'Nếu chọn $b = 4, a = %s$ và thứ tự các đoạn là: nằm ngang (mốc $2$ bằng $%s$), đi xuống $4$ đơn vị (mốc $3$ bằng $%s - 4 = %s < %s$), sau đó tăng $2$ lần mỗi lần $%s$ đơn vị về $%s$ thì hoàn toàn thỏa mãn đề bài.' % (a_test, y_start, y_start, y3_min, y_start, a_test, y_end)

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
