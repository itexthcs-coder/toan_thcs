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

def bt_dang16_p2_b3_c5_ds7(self):
    # Dạng 16 (Thực tế Y tế): Biểu đồ theo dõi thân nhiệt bệnh nhân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        t1 = Decimal('38.4') + Decimal(str(random.randint(0, 3))) * Decimal('0.1')
        t2 = Decimal('39.6') + Decimal(str(random.randint(0, 3))) * Decimal('0.1')
        t3 = Decimal('39.0') + Decimal(str(random.randint(0, 3))) * Decimal('0.1')
        t4 = Decimal('37.4') + Decimal(str(random.randint(0, 3))) * Decimal('0.1')
        t5 = Decimal('36.6') + Decimal(str(random.randint(0, 3))) * Decimal('0.1')

        giam_34 = t3 - t4
        giam_23 = t2 - t3
        giam_45 = t4 - t5

        s1, s2, s3, s4, s5 = [str(v).replace('.', ',') for v in [t1, t2, t3, t4, t5]]
        sg34 = str(giam_34).replace('.', ',')

        p_coords = [round(float(v - Decimal('36')) * 0.8, 2) for v in [t1, t2, t3, t4, t5]]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[->, line width=1pt] (0,0) -- (6.2,0) node[below] {Ngày};\n'
            '\\draw[->, line width=1pt] (0,0) -- (0,3.8) node[left] {Nhiệt độ ($^{\\circ}\\text{C}$)};\n'
            '\\foreach \\x in {1,2,3,4,5} { \\draw[line width=1pt] (\\x,0.08)--(\\x,-0.08) node[below] {$\\x$}; }\n'
            '\\foreach \\v/\\p in {36/0, 37/0.8, 38/1.6, 39/2.4, 40/3.2} { \\draw[line width=1pt] (0.08,\\p)--(-0.08,\\p) node[left] {$\\v$}; \\draw[dashed, gray!50] (0,\\p)--(5.5,\\p); }\n'
            '\\coordinate (P1) at (1,%s);\\coordinate (P2) at (2,%s);\\coordinate (P3) at (3,%s);\\coordinate (P4) at (4,%s);\\coordinate (P5) at (5,%s);\n'
            '\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4)--(P5);\n'
            '\\fill (P1) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (P2) circle (1pt) node[above] {$%s$};\n'
            '\\fill (P3) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (P4) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (P5) circle (1pt) node[below right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (p_coords[0], p_coords[1], p_coords[2], p_coords[3], p_coords[4], s1, s2, s3, s4, s5)
        )

        noidungcauhoi = (
            'Một bệnh nhân sốt xuất huyết được điều dưỡng theo dõi thân nhiệt lúc $6$ giờ sáng trong $5$ ngày liên tiếp và biểu diễn bằng biểu đồ đoạn thẳng như hình vẽ:\\* %s'
            % (tikz)
        )

        da1_d = '\\True Thân nhiệt của bệnh nhân giảm mạnh nhất trong khoảng thời gian từ Ngày $3$ sang Ngày $4$'
        da1_s = 'Thân nhiệt của bệnh nhân giảm mạnh nhất trong khoảng thời gian từ Ngày $2$ sang Ngày $3$'
        lg1 = 'Mức giảm thân nhiệt qua các ngày lần lượt là: Ngày $2$ sang Ngày $3$ giảm $%s^{\\circ}\\text{C}$; Ngày $3$ sang Ngày $4$ giảm $%s - %s = %s^{\\circ}\\text{C}$; Ngày $4$ sang Ngày $5$ giảm $%s^{\\circ}\\text{C}$. Vậy từ Ngày $3$ sang Ngày $4$ thân nhiệt giảm mạnh nhất.' % (
            str(giam_23).replace('.', ','), s3, s4, sg34, str(giam_45).replace('.', ',')
        )

        da2_d = '\\True Việc chia trục đứng bắt đầu từ $36^{\\circ}\\text{C}$ giúp làm nổi bật sự biến động thân nhiệt từng ngày hơn so với chia từ $0^{\\circ}\\text{C}$'
        da2_s = 'Nếu trục đứng được chia từ $0^{\\circ}\\text{C}$ đến $40^{\\circ}\\text{C}$ với bước nhảy $10^{\\circ}\\text{C}$, người xem sẽ dễ dàng nhận ra sự biến động thân nhiệt hơn'
        lg2 = 'Vì các số liệu thân nhiệt đều lớn (từ $36,6^{\\circ}\\text{C}$ đến $39,9^{\\circ}\\text{C}$) nhưng độ chênh lệch nhỏ nên không vẽ trục đứng bắt đầu từ $0^{\\circ}\\text{C}$ mà bắt đầu từ $36^{\\circ}\\text{C}$ để thấy rõ độ dốc biến thiên.'

        da3_d = '\\True Kể từ Ngày $2$ trở đi, biểu đồ có xu hướng đi xuống liên tục, cho thấy bệnh nhân đang hạ sốt dần'
        da3_s = 'Trong suốt $5$ ngày theo dõi, thân nhiệt bệnh nhân luôn có xu hướng giảm liên tục'
        lg3 = 'Từ Ngày $1$ sang Ngày $2$ thân nhiệt tăng (từ $%s^{\\circ}\\text{C}$ lên $%s^{\\circ}\\text{C}$), sau đó từ Ngày $2$ đến Ngày $5$ đường gấp khúc đi xuống liên tục cho thấy bệnh nhân hạ sốt dần.' % (s1, s2)

        da4_d = '\\True Tại Ngày $5$, thân nhiệt bệnh nhân đã trở về mức bình thường của người khỏe mạnh (khoảng $36,5^{\\circ}\\text{C} - 37^{\\circ}\\text{C}$)'
        da4_s = 'Tại Ngày $5$, bệnh nhân vẫn đang trong tình trạng sốt cao trên $38^{\\circ}\\text{C}$'
        lg4 = 'Tại Ngày $5$, thân nhiệt bệnh nhân đo được là $%s^{\\circ}\\text{C}$, nằm trong khoảng thân nhiệt bình thường ($36,5^{\\circ}\\text{C} - 37^{\\circ}\\text{C}$).' % (s5)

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
