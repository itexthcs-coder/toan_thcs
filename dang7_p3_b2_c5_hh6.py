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

def bt_dang7_p3_b2_c5_hh6(self):
    # Dạng 7: Đếm số dãy 3 chữ cái dạng ABA có tâm đối xứng lập từ tập chữ cái in hoa cho trước
    sym_pool = ['H', 'I', 'N', 'O', 'S', 'X', 'Z']
    asym_pool = ['A', 'B', 'C', 'E', 'K', 'M', 'T', 'U', 'V']
    k = random.choice([3, 4, 5, 6])
    m = random.choice([2, 3])
    chosen_sym = random.sample(sym_pool, k)
    chosen_asym = random.sample(asym_pool, m)
    all_letters = chosen_sym + chosen_asym
    random.shuffle(all_letters)
    distinct_flag = random.choice([True, False])

    if distinct_flag:
        ans = k * (k - 1)
    else:
        ans = k * k
    kq_str = str(ans)
    letters_str = ', '.join(all_letters)
    sym_str = ', '.join(sorted(chosen_sym))

    if distinct_flag:
        noidungcauhoi = (
            'Cho tập hợp gồm %s chữ cái in hoa viết theo nét cân đối: $%s$. Từ các chữ cái trên, bạn Lan viết các dãy gồm $3$ chữ cái có dạng $ABA$ (với $A$ và $B$ là hai chữ cái khác nhau). Có thể tạo được bao nhiêu dãy chữ cái như vậy mà cả dãy có tâm đối xứng?'
            % (k + m, letters_str)
        )
        loigiai = (
            'Trong các chữ cái đã cho, các chữ cái có tâm đối xứng là: $%s$ (gồm $%s$ chữ cái).\\\\'
            'Để dãy $ABA$ nhận chính giữa chữ $B$ làm tâm đối xứng, cả $A$ và $B$ đều phải là chữ cái có tâm đối xứng (khi quay $180^\\circ$ quanh tâm chữ $B$, chữ $B$ chồng khít lên chính nó và hai chữ $A$ ở hai bên đổi chỗ chồng khít lên nhau).\\\\'
            'Có $%s$ cách chọn chữ cái $A$ và $%s$ cách chọn chữ cái $B$ khác $A$.\\\\'
            'Vậy số dãy tạo được là: $%s \\cdot %s = %s$ (dãy).'
            % (sym_str, k, k, k - 1, k, k - 1, kq_str)
        )
    else:
        noidungcauhoi = (
            'Cho tập hợp gồm %s chữ cái in hoa viết theo nét cân đối: $%s$. Từ các chữ cái trên, bạn Lan viết các dãy gồm $3$ chữ cái có dạng $ABA$ (trong đó $A$ và $B$ có thể giống nhau hoặc khác nhau). Có thể tạo được bao nhiêu dãy chữ cái như vậy mà cả dãy có tâm đối xứng?'
            % (k + m, letters_str)
        )
        loigiai = (
            'Trong các chữ cái đã cho, các chữ cái có tâm đối xứng là: $%s$ (gồm $%s$ chữ cái).\\\\'
            'Để dãy $ABA$ có tâm đối xứng tại chính giữa $B$, cả $A$ và $B$ đều phải là chữ cái có tâm đối xứng.\\\\'
            'Có $%s$ cách chọn chữ cái $A$ và $%s$ cách chọn chữ cái $B$ (có thể trùng $A$).\\\\'
            'Vậy số dãy tạo được là: $%s \\cdot %s = %s$ (dãy).'
            % (sym_str, k, k, k, k, k, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
