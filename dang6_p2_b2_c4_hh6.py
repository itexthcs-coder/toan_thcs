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


def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang6_p2_b2_c4_hh6(self):
    L = random.randint(12, 20)
    W = random.randint(6, 10)

    noidungcauhoi = ('Thực hiện hoạt động gấp và cắt giấy từ một tờ giấy hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ theo Thực hành 2 (gấp, cắt hình thoi) và Thực hành 4 (gấp, cắt hình thang cân). Xét tính đúng, sai của các khẳng định sau:' % (L, W))

    l1 = [
        '\\True Để cắt được một hình thoi ở giữa tờ giấy, ta gấp đôi tờ giấy rồi gấp đôi một lần nữa để xuất hiện một góc vuông có cạnh là hai nếp gấp',
        'Để cắt được một hình thoi ở giữa tờ giấy, ta chỉ cần gấp đôi tờ giấy đúng $1$ lần'
    ]
    lg1 = ('Theo Thực hành 2 ý 3: ta phải gấp đôi rồi gấp đôi thêm một lần nữa (gấp tư) để tạo góc vuông của hai nếp gấp làm hai đường chéo vuông góc của hình thoi.')

    l2 = [
        '\\True Khi đã gấp tư tờ giấy, kẻ một đoạn thẳng nối hai điểm tùy ý trên hai cạnh của góc vuông (hai nếp gấp) rồi cắt theo đoạn thẳng đó và mở ra, ta luôn được một hình thoi',
        'Đoạn thẳng cắt nối hai điểm trên hai nếp gấp của tờ giấy gấp tư phải có hai đầu cách đều đỉnh góc vuông với khoảng cách đúng bằng nhau thì mới tạo được hình thoi'
    ]
    lg2 = ('Mỗi điểm trên một nếp gấp khi mở ra đối xứng qua hai nếp gấp vuông góc cho hai đường chéo vuông góc cắt nhau tại trung điểm mỗi đường, nên dù lấy hai điểm tùy ý trên hai nếp gấp góc vuông, mở ra luôn là hình thoi (còn nếu hai khoảng cách bằng nhau thì được hình vuông).')

    l3 = [
        '\\True Để cắt được một hình thang cân theo Thực hành 4, ta gấp đôi tờ giấy rồi cắt theo một đoạn thẳng nối hai điểm trên hai cạnh đối diện không chứa nếp gấp',
        'Để cắt hình thang cân theo Thực hành 4, ta cắt đoạn thẳng nối hai điểm trên cùng một cạnh'
    ]
    lg3 = ('Theo Thực hành 4: gấp đôi tờ giấy rồi cắt nối hai điểm trên hai cạnh đối diện (không chứa nếp gấp), khi mở ra hình tạo thành đối xứng qua nếp gấp nên là hình thang cân.')

    l4 = [
        '\\True Hai nếp gấp vuông góc khi mở hình thoi ra chính là hai đường chéo vuông góc của hình thoi đó',
        'Nếp gấp khi mở hình thang cân ra chính là một cạnh đáy của hình thang cân'
    ]
    lg4 = ('Hai nếp gấp vuông góc giao nhau tại tâm đối xứng của hình thoi chính là hai đường chéo vuông góc của hình thoi.')

    while True:
        a1 = random.choice(l1)
        a2 = random.choice(l2)
        a3 = random.choice(l3)
        a4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
