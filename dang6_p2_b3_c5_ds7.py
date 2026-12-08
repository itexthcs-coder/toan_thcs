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

def bt_dang6_p2_b3_c5_ds7(self):
    # Dạng 6: Tính thẳng hàng của các điểm dữ liệu khi đại lượng biến thiên đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d = random.choice([5, 10])
        p1 = random.choice([10, 15, 20])
        P = [p1 + i * d for i in range(4)]
        q4 = p1 + d // 2 if d == 10 else p1 + 5
        Q = [q4 + (3 - i) * d for i in range(4)]
        val_cut = Fraction(P[1] + P[2], 2)
        val_cut_str = str(val_cut) if val_cut.denominator == 1 else str(Decimal(val_cut.numerator)/Decimal(val_cut.denominator)).replace('.', ',')
        ti_so = Fraction(P[3], Q[3])
        ti_so_latex = str(ti_so.numerator) if ti_so.denominator == 1 else '\\dfrac{%s}{%s}' % (ti_so.numerator, ti_so.denominator)
        ti_so_sai = '\\dfrac{%s}{%s}' % (ti_so.numerator + 1, ti_so.denominator)

        noidungcauhoi = (
            'Cho hai dãy số liệu của đại lượng $P$ và $Q$ cùng đo tại $4$ thời điểm $T_1, T_2, T_3, T_4$ cách đều nhau:\\* '
            '- Dãy $P$: $%s;\\; %s;\\; %s;\\; %s$.\\* '
            '- Dãy $Q$: $%s;\\; %s;\\; %s;\\; %s$.'
            % (P[0], P[1], P[2], P[3], Q[0], Q[1], Q[2], Q[3])
        )

        da1_d = '\\True Cả $4$ điểm biểu diễn dãy $P$ cùng nằm trên một đường thẳng'
        da1_s = 'Cả $4$ điểm biểu diễn dãy $P$ tạo thành đường gấp khúc có độ dốc thay đổi'
        lg1 = 'Vì các mốc thời gian cách đều nhau và giá trị của $P$ tăng đều $%s$ đơn vị mỗi kì nên $4$ điểm biểu diễn dãy $P$ thẳng hàng.' % (d)

        da2_d = '\\True Cả $4$ điểm biểu diễn dãy $Q$ cùng nằm trên một đường thẳng'
        da2_s = 'Đường biểu diễn dãy $Q$ đi lên từ trái sang phải'
        lg2 = 'Vì các mốc thời gian cách đều nhau và giá trị của $Q$ giảm đều $%s$ đơn vị mỗi kì nên $4$ điểm biểu diễn dãy $Q$ cùng nằm trên một đường thẳng đi xuống.' % (d)

        da3_d = '\\True Giao điểm của hai đường biểu diễn $P$ và $Q$ nằm chính giữa khoảng thời gian từ $T_2$ đến $T_3$'
        da3_s = 'Giao điểm của hai đường biểu diễn $P$ và $Q$ nằm chính giữa khoảng thời gian từ $T_1$ đến $T_2$'
        lg3 = 'Tại $T_2$, $P = %s$ và $Q = %s$. Tại $T_3$, $P = %s$ và $Q = %s$. Do tốc độ tăng của $P$ bằng tốc độ giảm của $Q$ ($%s$ đơn vị/kì) nên hai đoạn thẳng cắt nhau tại chính giữa khoảng $T_2$ và $T_3$ (ở mức giá trị $%s$).' % (P[1], Q[1], P[2], Q[2], d, val_cut_str)

        da4_d = '\\True Tại thời điểm $T_4$, tỉ số giá trị của $P$ và $Q$ bằng $%s$' % (ti_so_latex)
        da4_s = 'Tại thời điểm $T_4$, tỉ số giá trị của $P$ và $Q$ bằng $%s$' % (ti_so_sai)
        lg4 = 'Tại thời điểm $T_4$, tỉ số giữa giá trị của $P$ và $Q$ là $\\dfrac{%s}{%s} = %s$.' % (P[3], Q[3], ti_so_latex)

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
