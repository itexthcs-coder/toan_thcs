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

def bt_dang20_p4_b3_c4_hh7(self):
    # Dạng 20: Bài toán thực tế chế tạo khung cánh diều sáo truyền thống
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_AB = random.randint(40, 60)
        len_AC = random.randint(65, 95)
        len_CB = random.randint(50, 75)
        ang_BAD = random.choice([80, 90, 100, 110])
        half_BAD = ang_BAD // 2

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2.5);\n"
            "\\coordinate (C) at (0,-2.5);\n"
            "\\coordinate (B) at (-2.0,0.4);\n"
            "\\coordinate (D) at (2.0,0.4);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\fill (B) circle (1pt) node[left] {$B$};\n"
            "\\fill (D) circle (1pt) node[right] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Khi làm khung cho một chiếc diều sáo, bạn Nam dùng một thanh tre thẳng $AC = %s\\text{ cm}$ làm trục sống lưng của diều. Bạn buộc hai thanh nan tre $AB$ và $AD$ có cùng độ dài ($AB = AD = %s\\text{ cm}$) vào đầu $A$ của trục sống lưng sao cho góc tạo bởi hai thanh nan là $\\widehat{BAD} = %s^\\circ$ và trục $AC$ là tia phân giác của góc $\\widehat{BAD}$. Sau đó, bạn tiếp tục buộc hai thanh nan tre $CB$ và $CD$ nối từ đuôi diều $C$ đến hai đầu cánh $B$ và $D$. \\\\*
            a) Chứng minh rằng hai nửa cánh diều $\\Delta ABC$ và $\\Delta ADC$ bằng nhau. \\\\*
            b) Tính độ dài thanh nan $CD$ biết $CB = %s\\text{ cm}$, và giải thích vì sao việc làm cho $\\Delta ABC = \\Delta ADC$ giúp chiếc diều giữ được thăng bằng khí động học khi bay lên cao?
            %s'''
            % (len_AC, len_AB, ang_BAD, len_CB, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $AC$ là tia phân giác của $\\widehat{BAD} = %s^\\circ$ nên $\\widehat{BAC} = \\widehat{DAC} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\*
            Xét $\\Delta ABC$ và $\\Delta ADC$ có:\\\\*
            $AB = AD = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{BAC} = \\widehat{DAC} = %s^\\circ$ (chứng minh trên);\\\\*
            $AC$ là cạnh chung ($AC = %s\\text{ cm}$).\\\\*
            Vậy $\\Delta ABC = \\Delta ADC$ (c.g.c).
            \\item Từ $\\Delta ABC = \\Delta ADC$ (chứng minh ở câu a), suy ra $CD = CB = %s\\text{ cm}$ (hai cạnh tương ứng) và $\\widehat{ABC} = \\widehat{ADC}$ (hai góc tương ứng).\\\\*
            Nhờ $\\Delta ABC = \\Delta ADC$, hai nửa cánh diều ở hai bên trục sống lưng $AC$ có diện tích bằng nhau, hình dạng hoàn toàn đối xứng và kích thước các thanh nan tương ứng bằng nhau ($AB = AD, CB = CD$). Điều này giúp trọng tâm của diều nằm đúng trên trục đối xứng $AC$ và lực cản của gió tác dụng lên hai bên cánh diều cân bằng nhau, giúp diều bay thẳng và ổn định trên không trung.
            \\end{enumEX}'''
            % (ang_BAD, ang_BAD, half_BAD, len_AB, half_BAD, len_AC, len_CB)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
