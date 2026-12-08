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

def bt_dang8_p4_b1_c5_ds7(self):
    # Dạng 8: Phân biệt dữ liệu rời rạc và liên tục ở mức độ trực quan (Số đếm vs. Số đo)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_ban = 5
        ace = [randint(0, 3) for _ in range(so_ban)]
        chieu_cao = [round(random.uniform(1.48, 1.68), 2) for _ in range(so_ban)]
        cc_str = [str(h).replace('.', ',') for h in chieu_cao]

        noidungcauhoi = (
            '''Một nhóm gồm $5$ học sinh thực hiện khảo sát hai thông tin của các thành viên trong nhóm và thu được bảng số liệu sau:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|c|}
\\hline
Học sinh & Bạn 1 & Bạn 2 & Bạn 3 & Bạn 4 & Bạn 5 \\\\
\\hline
Số anh chị em ruột (Tập X) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Chiều cao tính bằng mét (Tập Y) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
a) Hai tập dữ liệu X và Y thuộc loại dữ liệu nào?\\\\
b) Hãy chỉ ra sự khác biệt về mặt giá trị số học có thể nhận được giữa Tập X và Tập Y (tập nào chỉ nhận giá trị là số tự nhiên thông qua phép đếm, tập nào có thể nhận giá trị số thập phân bất kỳ trong một khoảng thông qua phép đo?).'''
            % (
                ace[0], ace[1], ace[2], ace[3], ace[4],
                cc_str[0], cc_str[1], cc_str[2], cc_str[3], cc_str[4]
            )
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Cả hai tập dữ liệu X (số anh chị em ruột) và Tập Y (chiều cao) đều là \\textbf{dữ liệu là số} (số liệu / dữ liệu định lượng).
\\item Sự khác biệt về bản chất giá trị số học giữa hai tập dữ liệu:\\\\
- \\textbf{Tập X} thu được bằng \\textit{phép đếm} nên giá trị của nó chỉ có thể là các số tự nhiên ($0; 1; 2; 3; \\dots$), không thể nhận các giá trị thập phân ở giữa hai số tự nhiên liên tiếp (ví dụ không thể có $1,5$ người anh chị em ruột).\\\\
- \\textbf{Tập Y} thu được bằng \\textit{phép đo lường} nên giá trị của nó có thể nhận mọi số thập phân trong một khoảng thực tế (ví dụ giữa $1,50\\text{ m}$ và $1,51\\text{ m}$ vẫn có thể có $1,505\\text{ m}$ tùy thuộc vào độ chính xác của dụng cụ đo).
\\end{enumEX}'''
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
