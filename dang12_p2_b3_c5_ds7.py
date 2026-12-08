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

def bt_dang12_p2_b3_c5_ds7(self):
    # Dạng 12: Biến thiên của dãy số liệu chứa tham số m và phép tịnh tiến đồ thị
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a1 = random.randint(3, 5)
            a2 = random.randint(1, 2)
            a3 = random.randint(8, 11)
            a4 = random.randint(5, 7)
            tong_he_so = a1 + a2 + a3 + a4
            if tong_he_so % 5 == 0 and (a3 - a2 > a1) and (a3 - a2 > a3 - a4):
                tb_add = tong_he_so // 5
                break
        m_val = random.choice([10, 15, 20])

        tabular = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Mốc thời gian & $t_1$ & $t_2$ & $t_3$ & $t_4$ & $t_5$ \\\\ \\hline\n'
            'Giá trị $K$ & $m$ & $m + %s$ & $m + %s$ & $m + %s$ & $m + %s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (a1, a2, a3, a4)
        )

        noidungcauhoi = (
            'Cho bảng thống kê giá trị của đại lượng $K$ qua $5$ mốc thời gian cách đều nhau (với $m > 0$):\\* %s'
            % (tabular)
        )

        da1_d = '\\True Tốc độ thay đổi của $K$ (xét về độ lớn chênh lệch) lớn nhất nằm ở giai đoạn từ $t_3$ đến $t_4$'
        da1_s = 'Tốc độ thay đổi của $K$ (xét về độ lớn chênh lệch) lớn nhất nằm ở giai đoạn từ $t_1$ đến $t_2$'
        lg1 = 'Độ lớn chênh lệch qua từng giai đoạn lần lượt là: $%s$ (từ $t_1$ đến $t_2$), $%s$ (từ $t_2$ đến $t_3$), $%s$ (từ $t_3$ đến $t_4$) và $%s$ (từ $t_4$ đến $t_5$). Vậy giai đoạn từ $t_3$ đến $t_4$ có tốc độ thay đổi lớn nhất.' % (a1, a1 - a2, a3 - a2, a3 - a4)

        da2_d = '\\True Nếu $m = %s$ thì hiệu giữa giá trị lớn nhất và nhỏ nhất của bộ số liệu trên là $%s$' % (m_val, a3)
        da2_s = 'Nếu $m = %s$ thì hiệu giữa giá trị lớn nhất và nhỏ nhất của bộ số liệu trên là $%s$' % (m_val, a3 + 2)
        lg2 = 'Giá trị lớn nhất là $m + %s$ và giá trị nhỏ nhất là $m$, do đó hiệu giữa chúng luôn bằng $(m + %s) - m = %s$.' % (a3, a3, a3)

        da3_d = '\\True Khi thay đổi giá trị của $m$ và giữ nguyên đơn vị chia trên trục đứng, hình dạng và độ dốc của đường gấp khúc không thay đổi'
        da3_s = 'Khi tăng giá trị của $m$ thì độ dốc của các đoạn thẳng trên biểu đồ cũng tăng theo'
        lg3 = 'Việc thay đổi $m$ chỉ làm tịnh tiến toàn bộ đường gấp khúc lên trên hoặc xuống dưới theo phương thẳng đứng, không làm thay đổi hiệu giữa các điểm nên hình dạng và độ dốc giữ nguyên.'

        da4_d = '\\True Trung bình cộng của $5$ giá trị trên bằng $m + %s$' % (tb_add)
        da4_s = 'Trung bình cộng của $5$ giá trị trên bằng $m + %s$' % (tb_add + 1)
        lg4 = 'Trung bình cộng của $5$ giá trị là $\\dfrac{5m + (%s + %s + %s + %s)}{5} = \\dfrac{5m + %s}{5} = m + %s$.' % (a1, a2, a3, a4, a1 + a2 + a3 + a4, tb_add)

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
