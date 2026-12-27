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

def bt_dang6_p2_b2_c5_hh6(self):
    # Dạng 6: Hoàn thiện hình trên lưới ô vuông để nhận điểm O làm tâm đối xứng (TikZ)
    u = random.choice([1, 2, 3])
    s_o = u * u
    mau = random.choice(['m1', 'm2'])

    if mau == 'm1':
        # 4 o: (1.0, 1.5) va (1.5, 1.0) da doi xung qua O=(1.5, 1.5)!
        # Con (0.5, 2.0) va (1.0, 2.0) chua co doi xung -> can them 2 o: (2.0, 0.5) va (1.5, 0.5)!
        cells = [(1.0, 1.5), (1.5, 1.0), (0.5, 2.0), (1.0, 2.0)]
        k = 4
        them = 2
        tong_o = 6
        co_san = 2
        co_truc = False
        truc_mota = 'Hình hoàn chỉnh gồm $6$ ô xếp lệch bậc thang ($[(0.5,2),(1,2),(1,1.5),(1.5,1),(1.5,0.5),(2,0.5)]$) nên không có trục đối xứng'
    else:
        # 5 o: (0.5, 1.5), (1.0, 1.5), (1.0, 2.0), (1.5, 1.0), (2.0, 1.0)
        # (1.0, 1.5) & (1.5, 1.0) doi xung qua O; (0.5, 1.5) & (2.0, 1.0) doi xung qua O!
        # Con (1.0, 2.0) -> can them 1 o la (1.5, 0.5)! Tong = 6 o!
        # Nhung thuc ra hay hon neu them 3 o cho mau 5 o co 1 cap doi xung -> tong 8 o:
        cells = [(0.5, 1.5), (0.5, 2.0), (1.0, 1.5), (1.5, 1.0), (1.0, 2.0)]
        # Cap (1.0, 1.5) va (1.5, 1.0) da doi xung qua O! Con 3 o: (0.5,1.5), (0.5,2.0), (1.0,2.0) -> can them 3 o -> tong 8 o!
        k = 5
        them = 3
        tong_o = 8
        co_san = 2
        co_truc = False

    dt_tong = tong_o * s_o

    fills = ''.join([
        '\\fill[black!25] (%s,%s) rectangle (%s,%s);\n\\draw[line width=0.9pt] (%s,%s) rectangle (%s,%s);\n'
        % (x, y, x + 0.5, y + 0.5, x, y, x + 0.5, y + 0.5)
        for x, y in cells
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.5cm, black!25, very thin] (0,0) grid (3.0,3.0);\n'
        '%s'
        '\\fill (1.5,1.5) circle (1.8pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (fills)
    )

    noidungcauhoi = (
        'Trên lưới ô vuông (mỗi ô vuông nhỏ có cạnh bằng $%s\\text{ cm}$) cho phần hình tô xám gồm $%s$ ô vuông và điểm $O$ (như hình vẽ). Bạn Bình muốn tô thêm ít nhất số ô vuông nhỏ để thu được hình hoàn chỉnh nhận điểm $O$ làm tâm đối xứng. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (u, k, tikz)
    )

    l1 = [
        ('\\True Trong $%s$ ô tô xám ban đầu đã có sẵn $1$ cặp gồm $2$ ô đối xứng nhau qua $O$' % (k),
         'Đúng. Hai ô tiếp giáp sát điểm $O$ ở phía trên-trái và phía dưới-phải đối xứng với nhau qua điểm $O$.'),
        ('Trong $%s$ ô tô xám ban đầu không có hai ô nào đối xứng nhau qua $O$' % (k),
         'Sai. Hai ô nằm sát điểm $O$ (một ô phía trên-trái và một ô phía dưới-phải) đã đối xứng nhau qua $O$.')
    ]
    l2 = [
        ('\\True Số ô vuông nhỏ ít nhất bạn Bình cần tô thêm là $%s$ ô' % (them),
         'Đúng. Đã có $2$ ô tự đối xứng nhau qua $O$, còn lại $%s - 2 = %s$ ô chưa có ảnh đối xứng qua $O$, nên cần tô thêm ít nhất $%s$ ô.' % (k, them, them)),
        ('Số ô vuông nhỏ ít nhất bạn Bình cần tô thêm là $%s$ ô' % (k),
         'Sai. Vì có $2$ ô đã đối xứng nhau qua $O$ rồi nên chỉ cần tô thêm ít nhất $%s$ ô cho $%s$ ô còn lại.' % (them, them))
    ]
    l3 = [
        ('\\True Hình hoàn chỉnh sau khi tô thêm gồm tất cả $%s$ ô vuông và có diện tích bằng $%s\\text{ cm}^2$' % (tong_o, dt_tong),
         'Đúng. Tổng số ô của hình hoàn chỉnh là $%s + %s = %s$ ô. Diện tích mỗi ô là $%s^2 = %s\\text{ cm}^2$, nên tổng diện tích là $%s \\cdot %s = %s\\text{ cm}^2$.' % (k, them, tong_o, u, s_o, tong_o, s_o, dt_tong)),
        ('Diện tích hình hoàn chỉnh sau khi tô thêm bằng $%s\\text{ cm}^2$' % (2 * k * s_o),
         'Sai. Hình hoàn chỉnh chỉ gồm $%s$ ô vuông (không phải $%s$ ô) nên diện tích bằng $%s\\text{ cm}^2$.' % (tong_o, 2 * k, dt_tong))
    ]
    l4 = [
        ('\\True Đường thẳng thẳng đứng đi qua $O$ không phải là trục đối xứng của hình hoàn chỉnh sau khi tô thêm',
         'Đúng. Khi gấp hình hoàn chỉnh theo đường thẳng đứng qua $O$, phần ở phía trên bên trái không chồng khít lên phần ở phía dưới bên phải.'),
        ('Sau khi tô thêm ít nhất, hình hoàn chỉnh nhận đường thẳng nằm ngang qua $O$ làm trục đối xứng',
         'Sai. Do các ô ban đầu và các ô tô thêm phân bố chéo qua tâm $O$, nên đường thẳng nằm ngang qua $O$ không chia hình thành hai nửa chồng khít khi gấp.')
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
