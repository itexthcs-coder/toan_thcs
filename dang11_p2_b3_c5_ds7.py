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

def bt_dang11_p2_b3_c5_ds7(self):
    # Dạng 11: Tính độ dài hình học của đoạn thẳng trên mặt phẳng tọa độ của biểu đồ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        scale_py = random.choice([1, 2])
        dx_cm = 3 * scale_py
        dy_cm = 4 * scale_py
        len_mn = 5 * scale_py
        cm_per_year = Decimal(str(dx_cm)) / Decimal('2')
        cm_per_year_str = str(cm_per_year).replace('.', ',')
        y2020 = random.choice([20, 30])
        y2022 = y2020 + dy_cm * 10
        y2021 = (y2020 + y2022) // 2

        noidungcauhoi = (
            'Trên hệ trục tọa độ của một biểu đồ đoạn thẳng, khoảng cách giữa hai vạch chia liên tiếp trên trục ngang ứng với $1$ năm là $%s\\text{ cm}$; khoảng cách giữa hai vạch chia liên tiếp trên trục đứng ứng với $10$ đơn vị là $1\\text{ cm}$. Xét đoạn thẳng $MN$ nối hai điểm dữ liệu của năm $2020$ (giá trị $%s$) và năm $2022$ (giá trị $%s$).'
            % (cm_per_year_str, y2020, y2022)
        )

        da1_d = '\\True Hình chiếu của đoạn thẳng $MN$ lên trục ngang có độ dài là $%s\\text{ cm}$' % (dx_cm)
        da1_s = 'Hình chiếu của đoạn thẳng $MN$ lên trục ngang có độ dài là $%s\\text{ cm}$' % (dx_cm + 1)
        lg1 = 'Từ năm $2020$ đến năm $2022$ là $2$ năm, ứng với độ dài trên trục ngang là $2 \\cdot %s = %s\\text{ cm}$.' % (cm_per_year_str, dx_cm)

        da2_d = '\\True Hình chiếu của đoạn thẳng $MN$ lên trục đứng có độ dài là $%s\\text{ cm}$' % (dy_cm)
        da2_s = 'Hình chiếu của đoạn thẳng $MN$ lên trục đứng có độ dài là $%s\\text{ cm}$' % (dy_cm + 2)
        lg2 = 'Mức chênh lệch giá trị là $%s - %s = %s$ đơn vị, ứng với độ dài trên trục đứng là $\\dfrac{%s}{10} = %s\\text{ cm}$.' % (y2022, y2020, y2022 - y2020, y2022 - y2020, dy_cm)

        da3_d = '\\True Nếu năm $2021$ đại lượng này đạt giá trị $%s$ thì ba điểm dữ liệu của năm $2020, 2021, 2022$ thẳng hàng' % (y2021)
        da3_s = 'Nếu năm $2021$ đại lượng này đạt giá trị $%s$ thì ba điểm dữ liệu của năm $2020, 2021, 2022$ thẳng hàng' % (y2021 + 5)
        lg3 = 'Vì năm $2021$ nằm chính giữa năm $2020$ và năm $2022$ nên để ba điểm thẳng hàng thì giá trị năm $2021$ phải là trung bình cộng: $\\dfrac{%s + %s}{2} = %s$.' % (y2020, y2022, y2021)

        da4_d = '\\True Độ dài thực tế của đoạn thẳng $MN$ trên giấy vẽ bằng $%s\\text{ cm}$' % (len_mn)
        da4_s = 'Độ dài thực tế của đoạn thẳng $MN$ trên giấy vẽ bằng $%s\\text{ cm}$' % (dx_cm + dy_cm)
        lg4 = 'Áp dụng định lí Pythagore cho tam giác vuông có hai cạnh góc vuông là $%s\\text{ cm}$ và $%s\\text{ cm}$, độ dài đoạn $MN$ là $\\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.' % (dx_cm, dy_cm, dx_cm, dy_cm, len_mn)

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
