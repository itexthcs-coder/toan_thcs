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

def bt_dang10_p2_b3_c5_ds7(self):
    # Dạng 10: Tính chất đối xứng của hai bộ số liệu có tổng không đổi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        S = random.choice([100, 120, 200])
        mid = S // 2
        u2 = random.randint(25, mid - 10)
        u3 = S - u2
        inc_u = random.randint(10, 20)

        noidungcauhoi = (
            'Xét một biểu đồ đoạn thẳng kép theo dõi hai đại lượng $U$ và $V$ trong $5$ quý (Quý I đến Quý V). Biết tổng $U + V$ tại mỗi quý luôn không đổi và bằng $%s$.'
            % (S)
        )

        da1_d = '\\True Khi đường biểu diễn của $U$ đi lên thì đường biểu diễn của $V$ bắt buộc phải đi xuống'
        da1_s = 'Đường biểu diễn của $U$ và đường biểu diễn của $V$ có thể cùng đi lên trong một quý'
        lg1 = 'Vì $U + V = %s$ không đổi nên $V = %s - U$. Do đó khi $U$ tăng (đường đi lên) thì $V$ phải giảm (đường đi xuống).' % (S, S)

        da2_d = '\\True Hai đường biểu diễn của $U$ và $V$ đối xứng nhau qua đường thẳng nằm ngang có tung độ bằng $%s$' % (mid)
        da2_s = 'Hai đường biểu diễn của $U$ và $V$ đối xứng nhau qua đường thẳng nằm ngang có tung độ bằng $%s$' % (S)
        lg2 = 'Tại mọi quý, trung bình cộng của $U$ và $V$ luôn bằng $\\dfrac{U + V}{2} = \\dfrac{%s}{2} = %s$, nên hai đường biểu diễn đối xứng nhau qua đường thẳng nằm ngang ở mức $%s$.' % (S, mid, mid)

        da3_d = '\\True Nếu tại Quý II, $U$ đạt giá trị $%s$ và tại Quý III, $U$ đạt giá trị $%s$ thì hai đường biểu diễn cắt nhau tại một điểm có tung độ bằng $%s$' % (u2, u3, mid)
        da3_s = 'Nếu tại Quý II, $U$ đạt giá trị $%s$ và tại Quý III, $U$ đạt giá trị $%s$ thì hai đường biểu diễn không cắt nhau' % (u2, u3)
        lg3 = 'Tại Quý II: $U = %s < V = %s$. Tại Quý III: $U = %s > V = %s$. Do đó hai đoạn thẳng cắt nhau trên trục đối xứng có tung độ bằng $%s$.' % (u2, S - u2, u3, S - u3, mid)

        da4_d = '\\True Nếu mức tăng của $U$ từ Quý I đến Quý II là $%s$ đơn vị thì mức giảm của $V$ trong cùng khoảng thời gian đó cũng là $%s$ đơn vị' % (inc_u, inc_u)
        da4_s = 'Nếu mức tăng của $U$ từ Quý I đến Quý II là $%s$ đơn vị thì mức giảm của $V$ trong cùng khoảng thời gian đó là $%s$ đơn vị' % (inc_u, 2 * inc_u)
        lg4 = 'Vì $U_2 - U_1 = %s$ và $U_1 + V_1 = U_2 + V_2 = %s$ nên $V_1 - V_2 = U_2 - U_1 = %s$ đơn vị.' % (inc_u, S, inc_u)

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
