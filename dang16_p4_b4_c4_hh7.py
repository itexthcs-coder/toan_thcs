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

def bt_dang16_p4_b4_c4_hh7(self):
    # Dạng 16: Thực tế - Đo chiều rộng khúc sông qua tam giác vuông bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cd = random.randint(35, 85)
        ob = random.randint(20, 40)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (O) at (2.2,0);\n'
            '\\coordinate (C) at (4.4,0);\n'
            '\\coordinate (A) at (0,2.5);\n'
            '\\coordinate (D) at (4.4,-2.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (-0.8,2.5)--(5.2,2.5) (-0.8,0)--(5.2,0);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\draw[line width=1pt] (4.4,-0.25)--(4.15,-0.25)--(4.15,0);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (O) circle (1pt) node[above right] {$O$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Để đo chiều rộng $AB$ của một khúc sông mà không thể trực tiếp căng thước qua sông, một kĩ sư trắc địa thực hiện như sau: '
            'Từ điểm $B$ bên bờ sông, kẻ đường thẳng $Bx \\perp AB$. Trên tia $Bx$ lấy điểm $O$ làm mốc sao cho $OB = %s\\text{ m}$, sau đó lấy tiếp điểm $C$ sao cho $O$ là trung điểm của $BC$. '
            'Từ $C$, kẻ đường thẳng $Cy \\perp BC$ và đi dọc theo tia $Cy$ đến vị trí $D$ sao cho khi ngắm theo đường thẳng $DO$ thì điểm $D$, mốc $O$ và điểm $A$ bên kia bờ thẳng hàng.\\* '
            'a) Chứng minh $\\Delta ABO = \\Delta DCO$.\\* '
            'b) Nếu đoạn thẳng $CD$ đo được trên mặt đất là $%s\\text{ m}$ thì chiều rộng $AB$ của khúc sông là bao nhiêu mét? Giải thích.'
            '%s'
            % (ob, cd, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Yếu tố hình học} & \\textbf{Ý nghĩa thực tế} & \\textbf{Giá trị đo đạc} \\\\ \n'
            '\\hline\n'
            '$OB = OC$ & Khoảng cách từ cọc mốc $O$ tới $B$ và $C$ & $%s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            '$\\widehat{ABO} = \\widehat{DCO} = 90^\\circ$ & Hướng ngắm vuông góc với bờ sông & $90^\\circ$ \\\\ \n'
            '\\hline\n'
            '$CD$ & Đoạn thẳng đo trực tiếp trên bờ & $%s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            '$AB$ & Chiều rộng khúc sông cần tìm & $%s\\text{ m}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $Bx \\perp AB$ và $Cy \\perp BC$ nên $\\widehat{ABO} = \\widehat{DCO} = 90^\\circ$.\\* '
            'Xét hai tam giác vuông $\\Delta ABO$ (vuông tại $B$) và $\\Delta DCO$ (vuông tại $C$), ta có:\\* '
            '$OB = OC = %s\\text{ m}$ (vì $O$ là trung điểm của $BC$);\\* '
            '$\\widehat{AOB} = \\widehat{DOC}$ (hai góc đối đỉnh vì $A, O, D$ thẳng hàng).\\* '
            'Vậy $\\Delta ABO = \\Delta DCO$ (cạnh góc vuông -- góc nhọn kề).\n'
            '\\item Vì $\\Delta ABO = \\Delta DCO$ nên $AB = CD$ (hai cạnh tương ứng).\\* '
            'Mà $CD = %s\\text{ m}$ nên $AB = %s\\text{ m}$.\\* '
            'Vậy chiều rộng của khúc sông là $%s\\text{ m}$.\n'
            '\\end{enumEX}'
            % (ob, cd, cd, ob, cd, cd, cd)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
