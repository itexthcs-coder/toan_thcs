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

def bt_dang17_p4_b3_c4_hh7(self):
    # Dạng 17: Bài toán thực tế đo khoảng cách qua sông (g.c.g)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_AC = random.randint(25, 45)
        ang_ACB = random.choice([50, 55, 60, 65])
        len_DE = Decimal(str(random.randint(350, 650))) / Decimal('10')
        str_DE = str(len_DE).replace('.', ',')

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (-2.4,0);\n"
            "\\coordinate (C) at (0,0);\n"
            "\\coordinate (D) at (2.4,0);\n"
            "\\coordinate (B) at (-2.4,2.2);\n"
            "\\coordinate (E) at (2.4,-2.2);\n"
            "\\draw[line width=1pt] (A)--(D) (A)--(B) (D)--(E) (B)--(E);\n"
            "\\fill (A) circle (1pt) node[below left] {$A$};\n"
            "\\fill (C) circle (1pt) node[above right] {$C$};\n"
            "\\fill (D) circle (1pt) node[above right] {$D$};\n"
            "\\fill (B) circle (1pt) node[above] {$B$};\n"
            "\\fill (E) circle (1pt) node[below] {$E$};\n"
            "\\node[above] at (0.8,1.2) {Sông};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Một người đứng tại vị trí $A$ trên bờ sông muốn xác định khoảng cách từ chỗ mình đứng đến một gốc cây cổ thụ tại vị trí $B$ ở bên kia bờ sông. Người đó đi dọc theo bờ sông một đoạn thẳng $AC = %s\\text{ m}$ (sao cho $AC \\perp AB$). Tại $C$, người đó dùng giác kế đo được góc $\\widehat{ACB} = %s^\\circ$. Sau đó, người đó tiếp tục đi thẳng theo hướng $AC$ thêm một đoạn $CD = %s\\text{ m}$ nữa (với $C$ nằm giữa $A$ và $D$). Từ điểm $D$, người đó đi theo hướng vuông góc với $AD$ (về phía ngược lại với bờ sông chứa $B$) cho đến khi dừng lại tại điểm $E$ sao cho ba điểm $E, C, B$ thẳng hàng. \\\\*
            a) Chứng minh rằng $\\Delta ABC = \\Delta DEC$. \\\\*
            b) Người đó đo được đoạn $DE = %s\\text{ m}$. Hãy cho biết khoảng cách từ vị trí $A$ đến gốc cây $B$ bên kia sông là bao nhiêu mét?
            %s'''
            % (len_AC, ang_ACB, len_AC, str_DE, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Theo cách xác định vị trí của người đo, ta có $AC \\perp AB$ và $DE \\perp AD$ nên $\\widehat{BAC} = \\widehat{EDC} = 90^\\circ$.\\\\*
            Xét $\\Delta ABC$ và $\\Delta DEC$ có:\\\\*
            $\\widehat{BAC} = \\widehat{EDC} = 90^\\circ$ (chứng minh trên);\\\\*
            $AC = DC = %s\\text{ m}$ (theo giả thiết);\\\\*
            $\\widehat{ACB} = \\widehat{DCE}$ (hai góc đối đỉnh vì ba điểm $E, C, B$ thẳng hàng và $C$ nằm giữa $A, D$).\\\\*
            Vậy $\\Delta ABC = \\Delta DEC$ (g.c.g).
            \\item Từ $\\Delta ABC = \\Delta DEC$ (chứng minh ở câu a), suy ra $AB = DE$ (hai cạnh tương ứng).\\\\*
            Mà $DE = %s\\text{ m}$ nên khoảng cách từ vị trí $A$ đến gốc cây $B$ bên kia sông là $AB = %s\\text{ m}$.
            \\end{enumEX}'''
            % (len_AC, str_DE, str_DE)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
